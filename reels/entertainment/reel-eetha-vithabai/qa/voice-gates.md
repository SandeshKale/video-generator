# Voice gates (OmniVoice clone of the liked opening take, speed 1.0, one take per breath group, best of 4 seeds by score)

| group | seed | Whisper coverage (gate 0.93–1.08) | speaking rate w/s | longest internal silence s | similarity to reference | score |
|---|---|---|---|---|---|---|
| g1 | 0 | 1.00 PASS | 3.8 | 0.23 PASS | 0.954 | 95.3 |
| g2 | 0 | 1.00 PASS | 3.5 | 0.06 PASS | 0.949 | 89.2 |
| g3 | 0 | 1.00 PASS | 3.2 | 0.07 PASS | 0.960 | 100.0 |
| g4 | 1 | 0.95 PASS | 4.1 | 0.07 PASS | 0.952 | 84.6 |
| g5 | 3 | 0.98 PASS | 3.8 | 0.06 PASS | 0.980 | 96.2 |
| g6 | 0 | 1.02 PASS | 3.6 | 0.06 PASS | 0.939 | 88.2 |
| g7 | 0 | 1.00 PASS | 3.7 | 0.09 PASS | 0.960 | 101.1 |
| g8 | 0 | 1.00 PASS | 3.5 | 0.25 PASS | 0.970 | 95.1 |
| g9 | 0 | 0.98 PASS | 3.7 | 0.11 PASS | 0.969 | 101.5 |
| g10 | 0 | 1.00 PASS | 3.7 | 0.43 PASS | 0.975 | 104.4 |
| g11 | 2 | 1.00 PASS | 2.5 | 0.17 PASS | 0.979 | 86.8 |

## Pronunciation gate (Whisper forced to English letters; every proper noun and number)

- g1: Raj Kapoor ka offer thukra aisa kaha jata hai. Par kyun?
- g2: The film is based on the story of an actor who left cinema and chose a stage.
- g3: In the film, Shraddha Kapoor has become Vithabai, who is known as the drama queen of Pandharpur.
- g4: It reached 60 crore in 8 days.
- g5: In the stories, it is said that from childhood, Ghumantu Mandali sang, roamed the village, played the dholki, played the ghumru, the crowd stopped.
- g6: It is shown in the film that they rejected big offers because the livelihood of dozens of families was run by the same mind.
- g7: It is said that in the war of 1962, he gave an offer to the youth at the Barfeeli border.
- g8: But the family says that some things were shown wrong. The producer says that he is inspired by the events of the film book.
- g9: The court did not stop the release, but the final decision is yet to be made on the allegations. Who will tell the story of the artist and how?
- g10: Pariwaar ki Ijazat bina aisi film bandi chahiye? Comment mein batao ye usdost ko bhejo jo log sangeet sunta hai
- g11: Like, share and subscribe to nerdlogic.co

Heard correctly: Raj Kapoor, Shraddha Kapoor, Vithabai, Pandharpur, Ghumantu, dholki, Barfeeli (बर्फ़ीली), "60 crore", "8 days", 1962, nerdlogic.co.
**Soft spot:** घुँघरू was heard as "ghumru" (g5, all four seeds); please listen once to this word and to "नर्डलॉजिक डॉट सी ओ" (g11). Hindi Whisper also writes "गुंगु". No tempo change, no pause cutting after generation; designed pauses only (0.6–1.1 s) with a room-tone bed.

Voice and mix were **measured, not auditioned by ear** (no playback in this environment).

**Rate note:** several breath groups run above the 2.5–3.6 words/s target on Whisper's word count (g1 3.8, g4 4.1, g5 3.8, g7 3.7, g9 3.7, g10 3.7; the Hindi words are short). The narration was never sped up (speed 1.0, no post-tempo). If it feels hurried on a listen, the fix is a regenerate at a slower base speed, not an atempo.
