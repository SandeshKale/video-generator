# Scorecard: Grahan wali Mauni Amavasya (independent review of commit 2076b2ac, then fix pass)

Voice and Mix are judged from transcripts and measurements only. **Nobody has listened to the audio.**

| Axis | Independent score | After fix pass (my estimate, not re-reviewed) | Evidence |
|---|---|---|---|
| Hook | 7 | 7-8 | Voice and 6 Feb 2027 date from frame 0; ring clip was murky, now brighter (clip 1.0, less dimming) |
| Story/Script | 8 | 8 | cause chain, facts match ledger |
| Motion | 6 | 7 | orbit diagram now animates (tilted moon orbit, trail, pulsing nodes), photons/glow on shadow diagram; change-cadence 0 stretches over 2 s (longest 1.0 s) |
| Voice | 5 (misread) | 6-7 | reviewer read `ratio` (a text-similarity score) as coverage. Recomputed coverage is 0.98-1.06 on 11 lines; g8 0.89 and g11b 0.72 are digit-token artifacts. Max 3.55 w/s by script count. Still unheard; g7 terms 82 |
| Mix | 8 | 8 | -14.0 LUFS, -1.5 dBTP, voice over rest median 27.1 / min 16.2 dB |
| Polish | 6 | 6-7 | bottom ~400 px is empty (y>1536 is the reserved Instagram zone; 1480-1536 free) |
| Realism | 6 | 6 | AI clips are generic and labelled; orrery marks glyph-like; no real footage |

**Verdict: DO NOT SHIP by the >=8-on-every-axis bar.** Single named blocker: footage realism and richness. The clips are low-resolution generic AI footage (480x854 upscaled), and the diagrams are schematic. Voice is unheard.

## Re-roll prompts (for the Drive folder; the folder is read-only to me, so they live here)
- ring-of-fire hero (shot01): "Photorealistic annular solar eclipse, bright thin orange-gold ring of fire around a pure black Moon disc, deep blue-black sky, sharp edges, slow subtle corona shimmer and drifting cloud wisps, locked camera, 9:16, no text".
- orrery (shot05): "Brass armillary sphere slowly rotating on a dark wooden desk, warm side light, perfectly smooth unmarked rings with no engraved symbols, steady tripod camera, 9:16".
- corona (shot09): "Total solar eclipse corona streamers slowly pulsing around a black disc, visible slow plasma motion, 9:16".
- chai (shot20): "Hand holding a clear glass of masala chai, steam rising, thumb resting stable on the rim, no finger deformation, 9:16".
