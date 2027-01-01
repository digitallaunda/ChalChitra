# Script: price-anchoring
language: hi
target_seconds: 50
answers_hook_at: 8
cta_asset: none
topic_type: sales
trigger: अगली site visit से पहले, जब broker तय करता है कि client को कौन सा flat पहले दिखाना है
retell: जो flat बेचना है उसे पहले मत दिखाओ; पहले उसी area का असली महंगा unit दिखाओ, फिर वो flat सस्ता लगता है

| # | role | VO | on screen | visual | facts |
|---|---|---|---|---|---|
| 1 | hook | जो flat दिलाना है, पहले मत दिखाओ. दूसरे number पर रखो. | जो दिलाना है: नंबर 2 पर | site-visit route with two slots; a starred flat card in slot 1 is already sliding back to slot 2 while slot 1 pulses empty | - |
| 2 | setup | सोचो, budget एक करोड़ बीस लाख. आप सीधे डेढ़ करोड़ का flat दिखाते हो. Client बोलता है, तीस लाख ज़्यादा है. नहीं होगा. | "30 लाख ज़्यादा है" | flat card tagged ₹1.5 Cr drops in alone; a client speech bubble pops with the quote; the card greys out and a "नहीं होगा" stamp lands | F25 |
| 3 | point | Client हर price को पहले सुने price से नापता है. | पहला price = पैमाना | a measuring tape unrolls from the first price tag across the next tags | F1 |
| 4 | rehook | तो पहले नंबर पर कौन सा flat दिखाएँ? | पहले नंबर पर? | the empty slot 1 pulses with a question mark; three blurred flat cards shuffle behind it | - |
| 5 | point | एक असली premium unit. उसी area में, तीस से पचास percent महंगा. बोलो: just for reference. Push मत करो. | 30-50% महंगा · असली unit | a taller premium card slides into slot 1 with a "+30-50%" tag; a small broker bubble types "just for reference" | F36, F37, F38 |
| 6 | proof | सोचो वही visit, उल्टे order में. पहले दो करोड़ बीस लाख का penthouse. फिर डेढ़ करोड़ वाला flat. अब वही flat affordable लगता है. | ₹2.2 Cr → ₹1.5 Cr | the ₹2.2 Cr card shows briefly in slot 1, then the same ₹1.5 Cr card from beat 2 arrives in slot 2; next to the tall card it now looks small and turns green | F26, F28, F29 |
| 7 | point | पर unit असली हो. नकली price बताओगे, तो भरोसा गया. | नकली anchor नहीं | a fake price tag is struck through and drops off; a "REAL UNIT" stamp slams on the premium card | F3, F46, F49 |
| 8 | payoff | तो अगली site visit पर order बदलो. पहले anchor, फिर वो flat जो दिलाना है. | Anchor पहले. Target दूसरा. | the route redraws: slot 1 premium card, slot 2 the starred flat; a tick lands on slot 2 | F54, F2 |
| 9 | cta | आप पहले कौन सा flat दिखाते हो? Comment में बताओ. | आपका पहला flat? | comment icon bounces under the two slots | - |

APPROVED: user, 2026-12-06
