"""Chatterbox Multilingual pacing variants for the Hindi lines (user liked chatterbox_default_H2, wants it slower).
   README tip: lower cfg_weight (~0.3) gives slower, more deliberate pacing; higher exaggeration speeds speech up."""
import time, torch, soundfile as sf, os
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
LINES = {
  'H1': 'बिल्डर बोलता है twelve hundred square feet. पर असली जगह? सिर्फ़ seven eighty.',
  'H2': 'Rate five thousand per square foot, total sixty लाख. पर असली जगह पे rate पड़ता है seven thousand six hundred ninety two.',
}
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'slow'); os.makedirs(OUT, exist_ok=True)
m = ChatterboxMultilingualTTS.from_pretrained(device='mps')
for cfg, ex in [(0.3, 0.5), (0.3, 0.35), (0.2, 0.3)]:
    for key, text in LINES.items():
        torch.manual_seed(7); t0 = time.time()
        wav = m.generate(text, language_id='hi', cfg_weight=cfg, exaggeration=ex).squeeze().cpu().numpy()
        f = f'{OUT}/chatterbox_{key}_cfg{cfg}_ex{ex}.wav'; sf.write(f, wav, m.sr)
        print(f'{os.path.basename(f):40} {len(wav)/m.sr:5.2f}s  gen {time.time()-t0:4.0f}s', flush=True)
