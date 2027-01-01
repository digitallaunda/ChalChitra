# QA report: price-anchoring
2026-12-06 22:49 · film sha256 87b61280032a

**AUTO: PASS** · 0 blockers · 4 warnings

## Blockers (must fix)

## Warnings (judge each one, write the decision in NOTES.md)
- [VOICE] l3: 199 WPM (window 105-195): "Client हर price को पहले सुने price से नापता है."
- [SYNC] "नंबर" shown at 0.1s, said at about 19.0s
- [SYNC] "anchor" shown at 42.5s, said at about 49.1s
- [SYNC] "नहीं" shown at 42.5s, said at about 14.0s

## Passed
- [TECH] resolution 1080x1920 (need 1080x1920)
- [TECH] frame rate 30/1 (need 30/1)
- [TECH] audio aac (need aac)
- [TECH] duration 59.5 s (target 12-60, hard limit 90)
- [TECH] file size 7 MB (target <= 50, hard limit 100)
- [TECH] loudness -14.3 LUFS (need -14 ± 1.5)
- [TECH] true peak -2.3 dBFS (need <= -1.0)
- [TECH] dead air: none
- [HOOK] motion in the first 0.6 s: frame difference 7.60 (need >= 0.4; 0 = frozen opening)
- [SCENE] no frozen stretch of 2.5 s or more
- [HOOK] hooks designed by the hook-designer agent (Fable 5.2)
- [HOOK] a hook was chosen by the user (CHOSEN: in source/hooks.md)
- [BRAND] brand check ok
- [FACTS] the script passed script.py check, is unchanged since, and was approved by the user
- [LAYOUT] no off-frame, unsafe, overlapping, unreadable or empty stretches found
- [SCENE] no crowded or unchanging stretches
- [HOOK] hook text fully visible at 0.1s (need text by 0.5 s)
- [TIMING] VO lengths in film.html match the wav files
- [TIMING] captions: 9 entries for 9 VO lines
- [TIMING] captions use the measured word times from source/captions.json
- [CAPTIONS] caption text matches the script word for word
- [CAPTIONS] every caption phrase is 6 words or fewer
- [SOUND] 43 SFX cues
- [VOICE] source/vo.txt is the approved script, unchanged
- [VOICE] 9 lines transcribed (heard text is in the report for the reviewer)
- [FACTS] facts sheet passed facts.py check and has not changed since
- [FACTS] 2 numbers on screen/captions all found in the source
- [FACTS] every word on screen comes from the approved script, the facts sheet or the brand
- [COMPLIANCE] no banned claim words
- [COMPLIANCE] topic type "sales" needs no disclaimer
- [RIGHTS] assets ok: 0 logged files
- [RIGHTS] 6 sources carry a licence note
- [RIGHTS] no long passage copied from a copyrighted source
- [RIGHTS] NOTES.md with decisions and what was learned
- [NOVELTY] opening and key frames differ from the other episodes
- [NOVELTY] the hook line is new in this IP

## Voice: what Whisper heard, per line
- l1: जो फ्लैट दिलाना है पहले मत दिखाँ। दूसरे नमबर पर रखो।
- l2: सोचो बजट एक करोर बीस लाख. आप सीधे डेड़ करोर का फ्लैट दिखाते हो, क्लाइंट बोलता है, तीस लाख ज्यादा है. नहीं होगा.
- l3: क्लाइंट हर प्राइस को पहले सुने प्राइस से नापता है।
- l4: तो पहले नंबर पर कौन सा फ्लैट दिखाएं?
- l5: एक असली प्रीमियम यूनिट उसी एरिया में 30 से 50% महेंगा बोलो just for reference पुश मत करो
- l6: सोचो वही विजिट उल्टे ओर्डर में. पहले दो करोर बीस लाख का पिंट हाउस, फिर देड़ करोर वाला फ्लैट. अब वही फ्लैट आफोर्डिबल लगता है.
- l7: पर यूनिट असली हो नकली प्राइस बताओगे तो भरोसा गया।
- l8: तो अगली साइट विजिट पर और्डर बदलो. पहले अंकर फिर वो फ्लैट जो दिलाना है.
- l9: आप पहले कौन सा फ्लैट दिखाते हो? कॉमेंट में बताओ.

