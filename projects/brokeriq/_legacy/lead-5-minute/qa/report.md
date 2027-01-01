# QA report: lead-5-minute
2026-11-29 22:22 · film sha256 c314eb62168c

**AUTO: FAIL** · 2 blockers · 4 warnings

## Blockers (must fix)
- [HOOK] hooks designed by the hook-designer agent (Fable 5.2)
- [HOOK] a hook was chosen by the user (CHOSEN: in source/hooks.md)

## Warnings (judge each one)
- [TECH] duration 63.6 s (target 15-60, hard limit 90)
- [BRAND] video is not inside an IP (legacy layout): no brand check possible
- [VOICE] l8: 88 WPM (window 105-195): "Lead आया? पाँच minute. बस."
- [FACTS] no source/facts.md: numbers checked against article.md only

## Passed
- [TECH] resolution 1080x1920 (need 1080x1920)
- [TECH] frame rate 30/1 (need 30/1)
- [TECH] audio aac (need aac)
- [TECH] file size 5 MB (target <= 50, hard limit 100)
- [TECH] loudness -14.4 LUFS (need -14 ± 1.5)
- [TECH] true peak -2.7 dBFS (need <= -1.0)
- [TECH] dead air: none
- [HOOK] motion in the first 0.6 s: frame difference 4.36 (need >= 0.4; 0 = frozen opening)
- [LAYOUT] no off-frame, unsafe, overlapping or empty stretches found
- [HOOK] hook text fully visible at 0.5s (need text by 0.5 s)
- [TIMING] VO lengths in film.html match the wav files
- [TIMING] captions: 8 entries for 8 VO lines
- [SOUND] 28 SFX cues
- [VOICE] 8 lines transcribed (heard text is in the report for the reviewer)
- [FACTS] 6 numbers on screen/captions all found in the source
- [NOVELTY] opening frame differs from sibling episodes
- [RIGHTS] NOTES.md with decisions and asset/licence notes

## Voice: what Whisper (hi) heard, per line
- l1: लीड आया. आप सोचते हो, बाद में कॉल करूंगा. यही गलती डील ले जाती है.
- l2: Buyer Magic Bricks 99 Acres और Housing.com तीनों पे फॉर्म भरता है. तीन से पाँच ब्रोकर्स एक साथ कॉल करते हैं.
- l3: मिट की एक स्टडी के मुताबिक 5 मिनिट में जवाब देने वाले का कनबर्शन 30 मिनिट वाले से 21 गुना ज्यादा होता है.
- l4: और 78% leads 30 minutes बाद थंडे पड़ जाते हैं।
- l5: Plan simple है. 30 सेकंड में WhatsApp आटो रिप्लाई. 2 मिन्यूट तक lead की details पढ़ो, फिर call 3 ring तक रुको.
- l6: Call पे चार सवाल, budget area, need, timeline, goal सिर्फ एक, site visit fix करना.
- l7: गुरगाओं के एक ब्रोकर ने रिस्पॉंस टाइम 47 मिनिट से 4 मिनिट किया. कन्वर्शन टु पॉंट 3 से 11.7 परसेंट.
- l8: लीड आया, 5 मिनिट, बस बाद दूप दूप,

