#!/usr/bin/env python3
"""Prepare one VO line for edge-tts: apply the pronunciation lexicon and split on pause marks.
   usage: vo_prep.py "<text>"  -> prints JSON [{"text":..., "pause_after": seconds}, ...]
   Pause marks (from KB 14 / Brain-Closkar voice standards):
     " | "  clause pause   0.22 s
     " || " reflective pause / before a figure  0.55 s
"""
import sys, re, json, os
LEX = os.path.join(os.path.dirname(__file__), '..', 'lexicon', 'hinglish.tsv')

def load_lex():
    rows = []
    for ln in open(LEX, encoding='utf-8'):
        ln = ln.split('#', 1)[0].rstrip('\n')
        if '\t' in ln:
            w, s = ln.split('\t', 1)
            if w.strip() and s.strip(): rows.append((w.strip(), s.strip()))
    rows.sort(key=lambda r: -len(r[0]))          # longest first ("3BHK" before "BHK")
    return rows

def apply_lex(text, rows):
    for w, s in rows:
        text = re.sub(r'(?<![\wऀ-ॿ])' + re.escape(w) + r'(?![\wऀ-ॿ])', s, text)
    return text

def main():
    text, rows = sys.argv[1], load_lex()
    out = []
    for part in re.split(r'(\s*\|\|?\s*)', text):
        if not part.strip(): continue
        if '|' in part:
            if out: out[-1]['pause_after'] = 0.55 if '||' in part else 0.22
            continue
        out.append({'text': apply_lex(part.strip(), rows), 'pause_after': 0.0})
    print(json.dumps(out, ensure_ascii=False))

if __name__ == '__main__':
    main()
