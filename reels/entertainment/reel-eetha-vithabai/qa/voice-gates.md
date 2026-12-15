# Voice gates (OmniVoice clone of the liked opening take, speed 1.0, one take per breath group, best of 4 seeds by score)

| group | seed | Whisper coverage (gate 0.93–1.08) | speaking rate w/s | longest internal silence s | similarity to reference | score |
|---|---|---|---|---|---|---|
| g1 | 0 | 1.00 PASS | 3.8 | 0.23 PASS | 0.954 | 95.3 |
| g2 | 0 | 1.00 PASS | 3.5 | 0.06 PASS | 0.949 | 89.2 |
| g3 | 0 | 1.00 PASS | 3.2 | 0.07 PASS | 0.960 | 100.0 |
| g4 (re-roll 15 Dec, day-11 figure) | 3 | 0.96 PASS (standalone gate; build gate 1.04) | 3.5 | 0.06 PASS | 0.944 | 88.4 |
| g5 (re-roll 15 Dec, ghungroo word) | 1 of 8 | 1.00 PASS | 3.4 | 0.06 PASS | 0.958 | 88.6 |
| g6 | 0 | 1.02 PASS | 3.6 | 0.06 PASS | 0.939 | 88.2 |
| g7 | 0 | 1.00 PASS | 3.7 | 0.09 PASS | 0.960 | 101.1 |
| g8 | 0 | 1.00 PASS | 3.5 | 0.25 PASS | 0.970 | 95.1 |
| g9 | 0 | 0.98 PASS | 3.7 | 0.11 PASS | 0.969 | 101.5 |
| g10 (re-roll 15 Dec, closing question made hypothetical) | 0 | 1.02 PASS | 3.8 | 0.29 PASS | 0.961 | 101.0 |
| g11 | 2 | 1.00 PASS | 2.5 | 0.17 PASS | 0.979 | 86.8 |

## Pronunciation gate (Whisper forced to English letters; every proper noun and number)

- g1: Raj Kapoor ka offer thukra aisa kaha jata hai. Par kyun?
- g2: The film is based on the story of an actor who left cinema and chose a stage.
- g3: In the film, Shraddha Kapoor has become Vithabai, who is known as the drama queen of Pandharpur.
- g4: The film crossed 91 crore in 11 days.
- g5: In the stories, it is said that from childhood, Ghumantu Mandli sang, Goongaun Ghumi, Dholki Baji, Gungru Baje, Bheed Ruk Gai.
- g6: It is shown in the film that they rejected big offers because the livelihood of dozens of families was run by the same mind.
- g7: It is said that in the war of 1962, he gave an offer to the youth at the Barfeeli border.
- g8: But the family says that some things were shown wrong. The producer says that he is inspired by the events of the film book.
- g9: The court did not stop the release, but the final decision is yet to be made on the allegations. Who will tell the story of the artist and how?
- g10: If the family doesn't agree, should we make such a film? Tell us in the comments. Send this to the friend who listens to music.
- g11: Like, share and subscribe to nerdlogic.co

Heard correctly: Raj Kapoor, Shraddha Kapoor, Vithabai, Pandharpur, Ghumantu, dholki, Barfeeli (बर्फ़ीली), "91 crore", "11 days", 1962, nerdlogic.co.
**Soft spot (flagged for the director's ear):** the ghungroo word in g5. The first take (spelled घुँघरू) was heard by English-forced Whisper as "ghumru". On 15 Dec all 8 seeds of g5 were re-rolled with the spoken form घुंघरू (anusvara; the on-screen caption keeps घुँघरू). Hindi Whisper still hears "गुंगु" in every seed (it drops the final syllable), and English-forced Whisper heard "Gungru" in only one seed (seed 1), "ghumru"/"ghumgru" in the others. Seed 1 is the one shipped. This is as good as ASR can tell: please listen once to "घुंघरू बजे" (about 20 s) and to "नर्डलॉजिक डॉट सी ओ" (g11). The standalone coverage script shows g11 at 0.90 only because Hindi Whisper writes "डॉट" as a bare dot; the build gate (number-aware) had it at 1.00 and the English-forced pass heard "nerdlogic.co" correctly. No tempo change, no pause cutting after generation; designed pauses only (0.4–1.1 s) with a room-tone bed. For the 15 Dec re-voice, g4's pause was shortened (0.407 s) and g5's lengthened (0.854 s) so that every later cue stays where it was.

Voice and mix were **measured, not auditioned by ear** (no playback in this environment).

**Rate note:** several breath groups run above the 2.5–3.6 words/s target on Whisper's word count (g1 3.8, g4 3.5, g5 3.4, g7 3.7, g9 3.7, g10 3.7; the Hindi words are short). The narration was never sped up (speed 1.0, no post-tempo). If it feels hurried on a listen, the fix is a regenerate at a slower base speed, not an atempo.
