# Voice report — RBI repo hike (OmniVoice, one voice, 9 breath groups, speed 1.0)

Engine: OmniVoice (k2-fsa/OmniVoice, CPU), Hindi, all-Devanagari spoken text (`script.json` field B). No reference take existed: g1 was designed (instruct "male, middle-aged, low pitch, indian accent"), 6 candidates, candidate 2 (seed 102, f0 136 Hz, pitch variation 4.3 st) chosen; g2–g9 are clones of that take (`create_voice_clone_prompt`), WavLM similarity 0.95–0.99. No tempo change, no cutting; pauses injected by `scripts/pause_inject.py` (13 inserted, 5.7 s) + group gaps from `scripts/pause_rules.py` (±12%) over a floor-matched band-limited room-tone bed.

Final file: `audio/voice_60s.wav` — 48 kHz stereo, exactly 60.000 s (2,880,000 samples), loudnorm once (two-pass, linear) -14.1 LUFS, true peak -1.5 dBFS. Voice ends at 59.09 s (the end-card hold sits on the last words).

| group | words heard (Whisper, digits suppressed) → issues | coverage |
|---|---|---|
| g1 | RBI … EMI **पंदरसो** पंचानवे रूपे महिना … कैसे? | 0.94 |
| g2 | "छह" heard "चेह/चेए" | 1.05 |
| g3 | ब्याज heard "व्याज/भ्याज" (likely Whisper spelling) | 1.00 |
| g4 | 43,391 / 44,986 heard "तैन्तालीस हजार तीन्सो इक्यानवे … चौवालीस हजार नौसो च्यासी" | 0.97 |
| g5 | "उन्नीस हज़ार" heard "नीस हजार" in the final mix | 1.00 |
| g6 | line reworded ("महीने के तीन सौ उन्नीस रुपये"); the take is heard "उन्नीस", the final mix "अधनीस" | 0.96 |
| g7 | फिक्स्ड heard "फिक्स/फिक्सट" | 0.98 |
| g8 | एफ डी, रेट, बैंक OK | 1.00 |
| g9 | भेजिए heard "भेजे"; शेयर heard "शेर"; brand heard Latin "nerdlogic .co" | 0.99 |

Whole 60 s mix transcribed again: coverage 0.978, ratio 95.

Pause report (`scripts/voice_pause_report.py`): silence 34 %, stops ≥ 0.4 s: 22 (one every 2.7 s), none over 1.5 s.

NOT auditioned by ear (no playback here). Whisper spelling of Hindi numerals and loanwords is unreliable, so these need one human listen before shipping: ₹1,595 (पन्द्रह सौ पंचानवे), ₹43,391, ₹44,986, उन्नीस in "उन्नीस हज़ार" and "तीन सौ उन्नीस", फिक्स्ड, फ्लोटिंग, "नर्ड लॉजिक डॉट सी ओ", भेजिए, शेयर, छह.
