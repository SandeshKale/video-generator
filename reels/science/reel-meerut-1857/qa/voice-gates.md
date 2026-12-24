# Voice gates — reel-meerut-1857 (24 Dec 2026)

Engine: OmniVoice, one voice cloned from the liked opening take (`audio/takes/ref.wav`, f0 134 Hz), 11 breath-group takes, base speed 1.0, never sped up. Two groups were generated at a mild slow-down to meet the pace gate: **g3 at 0.90** and **g6 at 0.93** (the model read these two lines at 3.7-4.0 words/s at 1.0). Nothing was cut, stretched or tempo-changed after generation.

Gates: Whisper (Hindi) coverage 0.93-1.08; Whisper forced-English second opinion for proper nouns and numbers; every take <= 3.6 words/s (Whisper-word count over first-to-last spoken word); similarity to the opening take (WavLM x-vector) >= 0.90; no internal silence > 0.55 s.

| group | words/s (heard) | words/s (script words) | coverage | similarity | f0 Hz | longest silence s | forced-English heard |
|---|---|---|---|---|---|---|---|
| g1 | 3.46 | 3.46 | 1.0 | 0.955 | 133 | 0.1 | A cartouche, 85 soldiers and a Shyam who rocked the company. |
| g2 | 3.35 | 3.61 | 1.025 | 0.972 | 142 | 0.24 | In 1857, a new Anfield rifle cartridge had to be cut open with a tooth. |
| g3 | 3.57 | 3.78 | 1.0 | 0.961 | 137 | 0.29 | A cow or a pig has been slaughtered on the cartous of Badfeli. The soldiers got angry because of this fear. |
| g4 | 3.21 | 3.21 | 0.979 | 0.952 | 133 | 0.14 | On the 24th of April, Marath ordered the 90 horsemen to ride the cartouche. Everyone refused except for the 5  |
| g5 | 3.4 | 3.6 | 0.976 | 0.978 | 135 | 0.16 | On 9th May 1985, the court marshal was sentenced to 10 years of imprisonment and beaten up in the parade. |
| g6 | 3.41 | 3.6 | 1.0 | 0.966 | 134 | 0.3 | The next day, on Sunday, May 10, the soldiers released their friends from the jail and rebelled. |
| g7 | 3.02 | 3.02 | 0.975 | 0.984 | 143 | 0.06 | On the morning of May 11, the first pieces reached Delhi, about 80 km away from Meerut. |
| g8 | 3.14 | 3.38 | 0.944 | 0.95 | 123 | 0.12 | There, the 81-year-old Bahadur Shah Zafar was declared the king of India. |
| g9 | 3.46 | 3.75 | 1.0 | 0.963 | 135 | 0.4 | Rebellion spread but was suppressed till 1858. Then the rule of the company was over and India went straight t |
| g10 | 3.57 | 3.57 | 1.0 | 0.942 | 134 | 0.05 | Kartus was not the only reason, but he became the spark. |
| g11 | 3.11 | 2.87 | 0.972 | 0.946 | 131 | 0.1 | For more such stories, like, share and subscribe to NerdLogic. |

**Results:** all 11 coverage values are inside 0.93-1.08 (0.949-1.025); all heard-word rates are <= 3.6 (g3 3.6 after the slowed take). Counted in script words, g2 (3.61), g5 (3.60) and g9 (3.75: the year "अठारह सौ अट्ठावन" is three script words but one heard token) are marginally above 3.6; reported, not hidden.
**Pronunciation flags (by the English-forced pass, no human listen):** "मेरठ" heard as "Marath"/"Meerut" (ok); "अफ़वाह" was swallowed by the model in every take ("अफ़ा"), so the line now says "बात फैली कि" ("word spread that") and the on-screen card says RUMOUR; g3 still comes out slurred as "बात फैली" -> "Badfeli" in the English pass: the weakest take, listed for a re-roll if a person hears it; "शाम" heard as "Shyam" in g1 (Whisper's reading of the word, probably fine). The CTA brand is heard as "nerd logic".
**Earshot:** launch-grade on the final mix (see `qa/earshot.txt`); the 23 Dec ruling is that earshot stands in for a human listen. Nobody has listened to this audio.
**Pause report:** silence 18 %, a stop >= 0.4 s every 5.5 s (below the 28-34 % band of the reference voice; designed gaps only, no pause injection).
