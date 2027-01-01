# QA report: agreement-vs-sale-deed
2026-11-29 22:22 · film sha256 017d85f93175

**AUTO: FAIL** · 3 blockers · 2 warnings

## Blockers (must fix)
- [TECH] file size 104 MB (target <= 50, hard limit 100)
- [HOOK] hooks designed by the hook-designer agent (Fable 5.2)
- [HOOK] a hook was chosen by the user (CHOSEN: in source/hooks.md)

## Warnings (judge each one)
- [BRAND] video is not inside an IP (legacy layout): no brand check possible
- [FACTS] no source/facts.md: numbers checked against article.md only

## Passed
- [TECH] resolution 1080x1920 (need 1080x1920)
- [TECH] frame rate 30/1 (need 30/1)
- [TECH] audio aac (need aac)
- [TECH] duration 54.4 s (target 15-60, hard limit 90)
- [TECH] loudness -14.2 LUFS (need -14 ± 1.5)
- [TECH] true peak -2.7 dBFS (need <= -1.0)
- [TECH] dead air: none
- [HOOK] motion in the first 0.6 s: frame difference 7.90 (need >= 0.4; 0 = frozen opening)
- [LAYOUT] no off-frame, unsafe, overlapping or empty stretches found
- [HOOK] hook text fully visible at 0.5s (need text by 0.5 s)
- [TIMING] VO lengths in film.html match the wav files
- [TIMING] captions: 8 entries for 8 VO lines
- [SOUND] 24 SFX cues
- [VOICE] 8 lines transcribed (heard text is in the report for the reviewer)
- [FACTS] 1 numbers on screen/captions all found in the source
- [NOVELTY] opening frame differs from sibling episodes
- [RIGHTS] NOTES.md with decisions and asset/licence notes

## Voice: what Whisper (hi) heard, per line
- l1: तोकन दे दिया, अग्रीमेंट साइन हो गया, तो फ्लाट आपका हो गया, नहीं,
- l2: Agreement to sell सिर्फ एक promise है. मैं बेचूंगा इन शर्तों पे ownership अभी transfer नहीं होती.
- l3: Sale deed असली transfer है. Register होने के बाद ही buyer legal owner बनता है.
- l4: सेल डीड का रेजिस्ट्रेशन लॉसे जरूरी है. सब रेजिस्ट्रार ओफिस में दो विटनिसेस के साथ.
- l5: अग्रीमेंट रेजिस्टर करना हमेशा जुरूरी नहीं पर करवा, वरना सेलर प्रॉपर्टी किसी और को भी बेच सकता है.
- l6: आम तोर पे अग्रीमेंट से डीड तक लगभग 90 दिन लगते हैं।
- l7: क्लाइंट को एक लाइन में समझाओ, अग्रीमेंट मतलब मैं बेचने का प्रॉमिस करता हूँ, सेल डीड मतलब लो अब तुम्हारा हुआ
- l8: और डॉक्यूमेंट्स हमेशा लॉयर से बनवा।

