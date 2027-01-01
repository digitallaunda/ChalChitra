import { KokoroTTS } from 'kokoro-js';
const tts = await KokoroTTS.from_pretrained('onnx-community/Kokoro-82M-v1.0-ONNX',{dtype:'q8',device:'cpu'});
const voice = process.argv[2] || 'bf_emma';
const lines = {
  l1:'Flying from {TOWN}?',
  l2:'Heathrow, from sixty pounds.',
  l3:'{AIRPORT}, Gatwick, Stansted and more, all at fixed fares.',
  l4:'Fare agreed upfront. No night or weekend surcharge.',
  l5:'A B C Taxis. Book today.',
};
for (const [k,t] of Object.entries(lines)) { const a = await tts.generate(t,{voice}); await a.save(`${voice}_${k}.wav`); }
