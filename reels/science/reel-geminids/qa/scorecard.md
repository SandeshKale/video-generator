# Geminids reel - independent QA scorecard (reviewer, 11 Dec 2026)
Reviewed: reel.mp4 (60.00 s, 1080x1920, 30 fps, H.264 + AAC), 60 frames at 1 s (360 px contact sheets) plus 4 spot frames (0.1 / 20 / 52 / 56 s), script.json, sources.md, gates.md, earshot-final, mix-report, qc3.json, voice_pause_report.
I cannot listen. Voice is judged only from Whisper heard-text, pause stats and rate; mix from the numbers.

| Axis | Score |
|---|---|
| Hook | 8 |
| Story | 8 |
| Motion | 7 |
| Voice | 6 (unheard, risk flags) |
| Mix | 8 |
| Polish | 7 |
| Realism / honesty | 8 |

## Evidence and fixes
**Hook 8.** 0.1 s is already composed: giant "150", ring, caption, voice at 0.04 s. Payoff by 3 s ("ये तारे नहीं हैं" by ~6 s). The visual under it is a Perseid still (labelled "जेमिनिड नहीं"), so frame 0 is honest but not a Geminid. No fix required.

**Story 8.** Chain is clear: 150/h -> not stars, Phaethon dust -> orbit -> 35 km/s grain -> 3600/150 = 24 s -> city ~15 vs dark sky -> Hanle/village roof -> when (13-14 Dec, Moon set) -> 20 min -> send to a friend. Ends with a loop to the hook. The ending is a generic CTA, but acceptable.

**Motion 7 (fix).** Flat 2D, as known. Several holds are near-static: 0-7 s (photo + ring, streak barely changes), 8-14 s (radar tiles drift only), 33-38 s (India map almost unchanged except small labels), 46-52 s (calendar/curve, small moving elements). The 24 s dial (23-29 s) and the 20-minute ring are the live scenes.
Fix: add one travelling element every ~2 s on the map scene (pulse on Hanle, slow zoom or pan), a slow push on the photo scenes, and a moving marker on the Moon-set curve.

**Voice 6 (cannot be raised without a listen).** Silence 30 %, 14 stops >= 0.4 s (one per 4.3 s, below the ~3 s reference), no pause > 1.5 s, 11 pauses of 0.8-1.5 s. qc3 heard-text (partial read):
- g2 heard "जेमिनेडूर का बौचार" for "जेमिनिड उल्का बौछार", ratio 89. This is the term the whole reel depends on; either a Whisper miss or a real mispronunciation.
- g3: "शुद्रग्रह" (क्षुद्रग्रह), "दूल" (धूल), "धर्ती".
- g4: "किलोमेटर", "गुसते" (घुसते); the g4 re-take has no score block, only "forced".
- Script TTS text s9 uses the phonetic "गाओं" (caption is correct); fine, but a risk.
A native listen of g2, g3, g4, g9 and g12 (the CTA brand) is required before posting. Until then I will not score above 6.

**Mix 8.** Voice over bed median 22.0 dB, p10 18.6, min 15.2 dB (above the 13 dB bar), -14.0 LUFS, TP -1.6 to -1.7 dBTP. earshot: launch-grade 21/23; remaining items are minor (thin sub, realness 0.68, 3 silent visual events at 1.67 / 40.53 / 47.73 s). Not auditioned. Optional fix: a soft sub hit under the 24 s reveal and the 150 -> ~15 bar drop.

**Polish 7 (fix).**
1. **Ticker is at the very top edge (y ~ 15-45 px, every frame), inside the <140 px exclusion zone** and small. The fix pass said "ticker in lower area", but it is not. Move it into y 1460-1500 (above 1536, x 150-918), or remove it.
2. The photo credit tag sits directly above the caption on every photo scene and, on the end card (52-59 s), the Perseid credit tag, "हर 24 सेकंड में एक" and LIKE/SHARE/SUBSCRIBE all crowd the CTA. Hide the credit tag (move it to the caption.md) or shrink it on the end card, and remove the leftover loop headline during the CTA hold (or hold it for under 1 s).
3. Caption paging: ~46 s a page showing only "के बाद।" after "तेरह और चौदह दिसंबर की रातें, आधी रात" splits the phrase and leaves an orphan. Re-page "आधी रात के बाद" together.
4. Content ends at y ~1250 and the area below the caption (y 1460-1920) is empty in most dark scenes. It is the Instagram UI zone, so acceptable, but the frame reads top-heavy; the ticker move above would help.
5. LIKE/SHARE/SUBSCRIBE spacing is uneven (SHARE is far from LIKE); equalise.

**Realism / honesty 8.** Good: Perseid photos tagged "(जेमिनिड नहीं)" with credits; "हमारा अनुमान" on ~15 (method in sources.md); dial "तेज़ किया / औसत, असली में अनियमित"; grain "बड़ा करके"; orbit "पैमाने पर आरेख"; ZHR labelled ideal sky; Arecibo radar image credited; NASA Black Marble credited. Sources.md tiers are B for most facts (IMO PDF itself not reached), so verify the IMO calendar before posting. The 13-14 Dec both-nights wording is accurate. Minor: the hook's "इसी हफ़्ते" is fine for a 12-13 Dec post. The "दिल्ली, अंतरिक्ष स्टेशन से" ISS image tag should be confirmed as a real Delhi photo.

## Typos / Devanagari
None found in captions (गिनने हैं, भेजिए, क्षुद्रग्रह, जेमिनिड all fine; "फ़ेथॉन" nukta consistent). The only oddity is the TTS-only "गाओं" in script.json s9.

## Safe zone / overlaps / static
- Ticker y < 140: FAIL (see Polish 1).
- Content x 150-918 and y < 1536: pass (credit tags and captions at y ~1330-1450).
- Overlaps: end card crowding (above); radar scene label strip over the tile at 8 s is touching the credit line (minor).
- Static stretches: see Motion.

## Verdict
SHIPPABLE: NO.
Axes below 8: Motion (7), Voice (6), Polish (7).
Required before ship: move or remove the top ticker, clean the end card, fix the "के बाद" paging, add the map/photo/curve motion, and get one human listen of g2/g3/g4/g9/g12 (including the CTA brand).

## Post-review polish (same day)
After this review: ticker now positioned at y 1472 (was at the page top), loop headline "हर 24 सेकंड में एक" starts 0.6 s before the crossfade, tag max-width 738. Re-rendered, 60.000 s, 1800 frames, clean decode, -14.0 LUFS, delivered TP -1.6, voice-over-bed median 22.0 / min 15.2, overlay-lint 0, earshot launch-grade. Not re-scored by the independent reviewer; Motion 7, Voice 6, Polish 7 are the reviewer's scores and stand until re-reviewed. Voice not heard by a person.
