# QA report: carpet-area
2026-11-30 00:45 · film sha256 7333f31e53de

**AUTO: FAIL** · 6 blockers · 21 warnings

## Blockers (must fix)
- [HOOK] hooks designed by the hook-designer agent (Fable 5.2)
- [HOOK] a hook was chosen by the user (CHOSEN: in source/hooks.md)
- [HOOK] hook text fully visible at 1s (need text by 0.5 s)
- [CAPTIONS] caption text differs from the script in l1, l2, l3, l4, l5, l6, l7, l8, l9
- [FACTS] numbers on screen/captions NOT found in the source: 749, 792, 842, 4978, 7164, 7667
- [RIGHTS] ASSETS CHECK FAILED:  - assets/mzzi-logo.png has no licence entry (assets.py add ...)  - film.html uses assets/mzzi-logo.png with no licence entry  - film.html loads a remote file (https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@): download it and log it

## Warnings (judge each one, write the decision in NOTES.md)
- [TECH] duration 62.4 s (target 12-60, hard limit 90)
- [BRAND] video is not inside an IP (legacy layout): no brand check possible
- [LAYOUT] text hard to read against what is behind it, 13-13s: "LIVING" (#roomT text) contrast 2.2:1, worst 2.2:1 (need 3:1 on average and no part below 1.5:1)
- [LAYOUT] text hard to read against what is behind it, 13-13s: "BEDROOM" (#roomT text) contrast 2.2:1, worst 2.2:1 (need 3:1 on average and no part below 1.5:1)
- [LAYOUT] text hard to read against what is behind it, 13-13s: "KITCHEN" (#roomT text) contrast 2.2:1, worst 2.2:1 (need 3:1 on average and no part below 1.5:1)
- [LAYOUT] text hard to read against what is behind it, 47-47s: "LIVING" (#roomT text) contrast 1.9:1, worst 1.9:1 (need 3:1 on average and no part below 1.5:1)
- [LAYOUT] text hard to read against what is behind it, 47-47s: "BEDROOM" (#roomT text) contrast 1.9:1, worst 1.9:1 (need 3:1 on average and no part below 1.5:1)
- [LAYOUT] text hard to read against what is behind it, 47-49s: "KITCHEN" (#roomT text) contrast 1.9:1, worst 1.9:1 (need 3:1 on average and no part below 1.5:1)
- [LAYOUT] text hard to read against what is behind it, 49-49s: "LIVING" (#roomT text) contrast 1.9:1, worst 1.3:1 (need 3:1 on average and no part below 1.5:1)
- [LAYOUT] text hard to read against what is behind it, 49-49s: "BEDROOM" (#roomT text) contrast 1.9:1, worst 1.3:1 (need 3:1 on average and no part below 1.5:1)
- [SCENE] 21 words on screen at 21-26s (keep to one idea: 16 words or fewer)
- [SCENE] 20 words on screen at 36-36s (keep to one idea: 16 words or fewer)
- [SCENE] 18 words on screen at 42-45s (keep to one idea: 16 words or fewer)
- [SCENE] 17 words on screen at 48-50s (keep to one idea: 16 words or fewer)
- [SCENE] 25 words on screen at 51-58s (keep to one idea: 16 words or fewer)
- [TIMING] captions are timed by text length, not by the spoken words: run tools/captions.py and pass CAPT to IP.captions
- [VOICE] l2: 205 WPM (window 105-195): "क्योंकि फ़्लैट के तीन size होते हैं."
- [SYNC] "rera" shown at 0.5s, said at about 46.5s
- [SYNC] "rera" shown at 48.0s, said at about 46.5s
- [FACTS] no source/facts.md: numbers checked against article.md only
- [FACTS] no script table in source/script.md: on-screen words not traced

## Passed
- [TECH] resolution 1080x1920 (need 1080x1920)
- [TECH] frame rate 30/1 (need 30/1)
- [TECH] audio aac (need aac)
- [TECH] file size 18 MB (target <= 50, hard limit 100)
- [TECH] loudness -14.0 LUFS (need -14 ± 1.5)
- [TECH] true peak -2.6 dBFS (need <= -1.0)
- [TECH] dead air: none
- [HOOK] motion in the first 0.6 s: frame difference 4.51 (need >= 0.4; 0 = frozen opening)
- [SCENE] no frozen stretch of 2.5 s or more
- [TIMING] VO lengths in film.html match the wav files
- [TIMING] captions: 9 entries for 9 VO lines
- [CAPTIONS] every caption phrase is 6 words or fewer
- [SOUND] 28 SFX cues
- [VOICE] 9 lines transcribed (heard text is in the report for the reviewer)
- [RIGHTS] no long passage copied from a copyrighted source
- [RIGHTS] NOTES.md with decisions and what was learned
- [NOVELTY] opening and key frames differ from the other episodes
- [NOVELTY] the hook line is new in this IP

## Voice: what Whisper heard, per line
- l1: बिल्दर बोलता है 1200 स्क्वेर फीट पर असली जगा है सिर्फ 780.
- l2: क्योंकि फ्लैट के तीन साइज होते हैं।
- l3: कार्पिट एरियर, दीवारों के अंदर का फ्लॉर जहां आप चलते हों.
- l4: Built-up, Carpet, Plus, दिवारों की मोटाई, Plus, बालकॉनी.
- l5: सूपर बिल्ट अप उपर से लॉबी, लिफ्ट और सीधियों का हिस्सा सबसे बड़ा नमबर इसलिए बिल्डर का फेवरिक.
- l6: 13BHK, Super Buildup 1200, Buildup लगभग 960, Carpet लगभग 780, यानी सिर्फ 65%.
- l7: रेट 5000 पर स्क्वेर फुट, टोटल 60 लाख. पर असली जगहे पे रेट पड़ता है 7692.
- l8: 2016 के आरी आरे के बाद प्राइस कार्पेट एरिया पे बताना ज़ूरी है।
- l9: तो हर फ्लाट को कार्पेट एरिया के रेट पे कंपेर करो। लोडिंग 35% से ज्यादा हो तो बिल्डर से सवाल पूछो।

