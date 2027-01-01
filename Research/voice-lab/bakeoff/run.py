"""Voice bake-off: same 4 lines through free local TTS models. Run one model per process (16 GB RAM).
   ~/.venvs/tts/bin/python run.py chatterbox|kokoro|veena
   Output: out/<model>_<voice>_<line>.wav  + out/timing.tsv (seconds to generate, audio seconds)."""
import sys, os, time, numpy as np, soundfile as sf
LINES = {
  'H1': 'बिल्डर बोलता है twelve hundred square feet. पर असली जगह? सिर्फ़ seven eighty.',
  'H2': 'Rate five thousand per square foot, total sixty लाख. पर असली जगह पे rate पड़ता है seven thousand six hundred ninety two.',
  'E1': 'Your builder says twelve hundred square feet. The space you actually walk on? Just seven hundred and eighty.',
  'E2': 'At five thousand rupees per square foot, the real rate on the space you can use is seven thousand six hundred and ninety two.',
}
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'); os.makedirs(OUT, exist_ok=True)

def save(model, voice, key, wav, sr, t0):
    gen = time.time() - t0
    f = f'{OUT}/{model}_{voice}_{key}.wav'; sf.write(f, np.asarray(wav, dtype=np.float32), sr)
    dur = len(wav) / sr
    open(f'{OUT}/timing.tsv', 'a').write(f'{model}\t{voice}\t{key}\t{gen:.1f}\t{dur:.2f}\n')
    print(f'{model:10} {voice:10} {key}  audio {dur:5.2f}s  gen {gen:5.1f}s', flush=True)

which = sys.argv[1]
if which == 'chatterbox':
    import torch
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    m = ChatterboxMultilingualTTS.from_pretrained(device='mps' if torch.backends.mps.is_available() else 'cpu')
    for key, text in LINES.items():
        torch.manual_seed(7); t0 = time.time()
        wav = m.generate(text, language_id='hi' if key[0] == 'H' else 'en')
        save('chatterbox', 'default', key, wav.squeeze().cpu().numpy(), m.sr, t0)

elif which == 'kokoro':
    from kokoro import KPipeline
    pipes = {'h': KPipeline(lang_code='h'), 'a': KPipeline(lang_code='a'), 'b': KPipeline(lang_code='b')}
    plan = [('h', 'hf_alpha', 'H'), ('h', 'hm_omega', 'H'), ('a', 'af_heart', 'E'), ('a', 'am_michael', 'E'), ('b', 'bm_george', 'E')]
    for lang, voice, kind in plan:
        for key, text in LINES.items():
            if key[0] != kind: continue
            t0 = time.time()
            wav = np.concatenate([a for _, _, a in pipes[lang](text, voice=voice)])
            save('kokoro', voice, key, wav, 24000, t0)

elif which == 'goonj':   # Kokoro-82M finetuned for Hindi / Indian English / Hinglish (BH-Builds, Apache-2.0)
    import torch
    from huggingface_hub import hf_hub_download
    from kokoro import KModel, KPipeline
    R = 'BH-Builds/goonj-1-82M'
    km = KModel(repo_id='hexgrad/Kokoro-82M', config=hf_hub_download(R, 'config.json'), model=hf_hub_download(R, 'kokoro_hindi_final.pth')).eval()
    pipes = {'h': KPipeline(lang_code='h', model=km), 'a': KPipeline(lang_code='a', model=km)}
    plan = [('h', 'hi_meera', 'H'), ('h', 'hi_ravi', 'H'), ('h', 'hi_shivani', 'H'), ('h', 'hi_atul', 'H'), ('a', 'en_priya', 'E'), ('a', 'en_arjun', 'E')]
    for lang, voice, kind in plan:
        vp = hf_hub_download(R, f'voices/{voice}.pt')
        for key, text in LINES.items():
            if key[0] != kind: continue
            t0 = time.time()
            wav = np.concatenate([a.numpy() if hasattr(a, 'numpy') else a for _, _, a in pipes[lang](text, voice=vp)])
            save('goonj', voice, key, wav, 24000, t0)

elif which == 'veena':
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer
    from snac import SNAC
    dev = 'mps' if torch.backends.mps.is_available() else 'cpu'
    tok = AutoTokenizer.from_pretrained('maya-research/Veena')
    model = AutoModelForCausalLM.from_pretrained('maya-research/Veena', dtype=torch.float16, attn_implementation='eager').to(dev).eval()
    snac = SNAC.from_pretrained('hubertsiuzdak/snac_24khz').eval().to(dev)
    SOS, EOS, SOH, EOH, SOA, EOA, BASE = 128257, 128258, 128259, 128260, 128261, 128262, 128266
    def gen(text, spk):
        ids = [SOH, *tok.encode(f'<spk_{spk}> {text}', add_special_tokens=False), EOH, SOA, SOS]
        with torch.no_grad():
            out = model.generate(torch.tensor([ids], device=dev), max_new_tokens=min(int(len(text) * 1.3) * 7 + 21, 1400),
                                 do_sample=True, temperature=0.4, top_p=0.9, repetition_penalty=1.05,
                                 pad_token_id=tok.pad_token_id, eos_token_id=[EOS, EOA])
        c = [t for t in out[0][len(ids):].tolist() if BASE <= t < BASE + 7 * 4096]
        c = c[:len(c) // 7 * 7]
        L = [[], [], []]
        for i in range(0, len(c), 7):
            L[0].append(c[i] - BASE); L[1] += [c[i+1] - BASE - 4096, c[i+4] - BASE - 4*4096]
            L[2] += [c[i+2] - BASE - 2*4096, c[i+3] - BASE - 3*4096, c[i+5] - BASE - 5*4096, c[i+6] - BASE - 6*4096]
        codes = [torch.tensor(l, dtype=torch.int32, device=dev).unsqueeze(0) for l in L]
        with torch.no_grad(): return snac.decode(codes).squeeze().clamp(-1, 1).cpu().numpy()
    for spk in ['kavya', 'agastya', 'maitri', 'vinaya']:
        for key, text in LINES.items():
            torch.manual_seed(7); t0 = time.time()
            save('veena', spk, key, gen(text, spk), 24000, t0)
