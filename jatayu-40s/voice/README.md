# Jatayu 40 s cut: narration master

`narration_master_40s.wav`: 40.000 s, 48 kHz / 24-bit mono, -16.0 LUFS integrated, -1.5 dBTP. Voice only.

Rebuild: `/opt/vo/bin/python -I build_40s.py assemble` (deterministic; reuses `takes/`). `build_40s.py takes` regenerates takes (resumable; `RETRY=g6` re-rolls one group).
Toolchain: python3.12 venv with `omnivoice==0.2.1`, `faster-whisper`, `pyloudnorm`, `librosa`, `rapidfuzz` (CPU). Models: `k2-fsa/OmniVoice`, `Systran/faster-whisper-medium`, `microsoft/wavlm-base-plus-sv`.

- Voice: OmniVoice clone of the branch's liked opening take (`reels/tech/reel-quick-commerce-itna-jaldi/audio/takes3/h1_ref.wav`) for every group, instruct `male, middle-aged, low pitch, indian accent`, `hi`, num_step 32.
- Pace: speed 0.88 (0.82 for line 9). At 1.0 the model read at 4.3-4.6 words/s, which is rushed. Synthesis was slowed, never sped up.
- TTS-only respellings (the script text in `script.json` is unchanged): जटायु -> जटायू, L9 लंका -> लन्का, nerdlogic.co -> नर्डलॉजिक डॉट सी ओ.
- Pauses: punctuation-driven room-tone insertion (`scripts/pause_rules.py` targets, +-12% jitter, only inside real silence).
- Premix: numpy placement on voice onsets, a continuous room-tone bed, loudness set to -16 LUFS, and a look-ahead limiter at -1.5 dBTP.

## Line placement (voice onset vs shot start)
| line | shot | shot start | voice start | offset | voice end |
|---|---|---|---|---|---|
| L1 | 1 | 0.0 | 0.04 | +0.04 | 1.59 |
| L2 | 2 | 2.5 | 1.94 | -0.56 | 5.14 |
| L3 | 3 | 5.0 | 5.69 | +0.69 | 7.97 |
| L4 | 4 | 7.5 | 8.47 | +0.97 | 9.53 |
| L5 | 5 | 10.0 | 10.08 | +0.08 | 12.27 |
| L6 | 7 | 15.0 | 15.04 | +0.04 | 16.76 |
| L7 | 8 | 17.5 | 17.17 | -0.33 | 19.14 |
| L8 | 9 | 20.0 | 20.04 | +0.04 | 21.41 |
| L9 | 11 | 25.0 | 23.82 | -1.18 | 26.43 |
| L10 | 12 | 27.5 | 26.83 | -0.67 | 28.55 |
| L11 | 13 | 30.0 | 28.95 | -1.05 | 32.15 |
| L12 | 14 | 32.5 | 32.55 | +0.05 | 35.45 |
| L13 | 15 | 35.0 | 35.85 | +0.85 | 37.36 |
| L14 | 16 | 37.5 | 37.89 | +0.39 | 39.80 |

Shots 6 and 10 carry no line. Lines 9-14 hold about 16.4 s of speech and pauses for 15 s of shots, so with sentence gaps at the 0.40 s floor, lines 9-11 still start 0.7-1.2 s before their shots.

## Takes (Whisper medium int8 at 16 kHz; coverage = heard/script skeleton length)
| group | seed | speed | coverage | ratio | sim to ref | words/s | tries | heard |
|---|---|---|---|---|---|---|---|---|
| g1 | 3001 | 0.88 | 0.98 | 96 | 0.954 | 3.83 | 2 | रावनसीताकोलेकरभागरहाथा।आसमानमेंकोईनहींथाजोरोकेसिवाएएकबूढेगिदकेजटाय। |
| g2 | 3053 | 0.88 | 0.96 | 98 | 0.973 | 3.74 | 1 | जटायूनेसीताकीआवासुनीऔरउड़चला,रावनकेसामनेआगया। |
| g3 | 3106 | 0.88 | 1.00 | 93 | 0.940 | 3.98 | 1 | पंजोसेचौटसेधनुषतोड़ारथतोड़ा |
| g4 | 3159 | 0.88 | 1.00 | 97 | 0.945 | 3.35 | 1 | पररावनकेपासथीचंदरहासतल्वार।एकहीवारपंखकटगय। |
| g5 | 3212 | 0.88 | 1.00 | 92 | 0.963 | 2.84 | 1 | जटायोजमीनपरघिरपड़ा। |
| g7 | 3320 | 0.88 | 1.00 | 88 | 0.953 | 3.88 | 5 | औररामकीगोदमेंप्रानत्याकदिये। |
| g8 | 3372 | 0.88 | 1.00 | 100 | 0.960 | 3.67 | 2 | एकबूढ़ापक्षीजिसनेराजासेलडनेमेंएकपलभीनहींसोचा। |
| g9 | 3424 | 0.88 | 1.00 | 96 | 0.960 | 3.55 | 1 | फिल्ममेंयहीसीनसबसेबढ़ाहैआवाजअनुपम्खेर। |
| g10 | 3477 | 0.88 | 0.96 | 94 | 0.973 | 3.33 | 1 | कहानीचुगईतोशेरकीजिएफालोकीजिएनर्डलॉजिक डॉट सी ओ |
| g6 | 3765 | 0.82 | 1.00 | 100 | 0.938 | 4.05 | 2 | आखिरीसांसमेंकहारावनसीताकोलन्कालेगयाहै। |
