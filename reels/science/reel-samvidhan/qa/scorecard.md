# Samvidhan reel: independent 7-axis re-score (delivered reel.mp4, round 2)

Reviewer did not build this. **No human listened to this audio; Voice is judged from data only.** Checked: ffprobe, ebur128 with peak=true on the file, and full-size and 360 px frames at 2.6/3.5/4.6 (seal 1), 40.2/41.2/42.3 (seal 2), 50.2/51.0/52.2 (slot 20), 55.4/56.5/57.4 (seal 3), 58.0/59.0/59.9 (end card). Motion was judged by eye on frames only; my numeric frame-diff run failed, so there is no measured number for the end card.

| Axis | Score | Basis |
|---|---|---|
| Hook | 8 | Frame 0 already shows the blurred Preamble with the claim, and the voice starts at 0.0 s. The "हाथ से लिखा" seal is now readable at 2.6-4.6 s. |
| Story/Script | 8 | Unchanged from round 1: a clear cause chain, hedged numbers, and a CTA. No forbidden facts were found. |
| Motion | 7 | Slot 20 is now a drifting paper-stack clip, so it is no longer a dead blob, but it is soft and low-detail. The end card (57.5-60 s) has a slow push, rotating ring dots and button pulses, yet 58.0 vs 59.0 vs 59.9 s differ only slightly (ring-dot sizes and a few px of scale). It is still a near-hold, only dressed up. |
| Voice | 7 (UNHEARD) | Data only: Whisper coverage g1-g9 is 0.935-1.033, inside the 0.93-1.08 gate (g8 at 0.935 is on the edge). About 2.8 w/s, speed 1.0 clone. Whisper-Hindi misheard several names, so it is not an independent pronunciation proof. `qa/pron_en.json` is unusable. The proper-noun and number ear-check (रायज़ादा, खुशनवीस, ढाई सौ, तीन सौ पंचानवे, नर्डलॉजिक) has not been done by any human. |
| Mix | 8 | Measured on the file: I = -14.2 LUFS, LRA 5.6, **true peak -1.4 dBFS (D4 fixed, target <= -1.0)**. Stereo AAC, 1080x1920, 30 fps, 60.000 s, 78.4 MB. `audio/mix-report.json` says TP -1.8 and LUFS -14.1; my measurement differs (-1.4 and -14.2), which is a different method but still within spec. The old note about a window with voice-over-rest at -33.6 dB was not re-investigated. |
| Polish | 7 | D1 is fixed (below), but new small defects remain. |
| Realism/physics | 7 | The AI tags are present on the hand-writing slot ("प्रतीकात्मक AI दृश्य") and the glass case ("AI दृश्य · असली केस नहीं"). Slot 20 has no AI tag, and its clip is a blurry, soft-focus paper stack. It reads as paper but is not sharp, and it is generic for "beautiful handwriting". The hand-writing shot has a generic grip, and the pen passes under the seal. |

**SHIPPABLE: NO.** Motion, Voice, Polish and Realism are 7, below the required 8.

## Round-1 defect verification (from actual mp4 frames)
- **D1 seal text: FIXED.**
  - "हाथ से लिखा" at 2.6/3.5/4.6 s is centred inside the red circle on two lines.
  - "सुरक्षित" at 40-42 s is centred.
  - The "संविधान" seal at 55-57 s keeps all text inside the circle. The tiny "हाथ से लिखा" line above it is cramped against the top of "संविधान" (they nearly touch) and is small at phone size. It is a nit, but it is not clean.
- **D2 slot 20: PARTLY FIXED.** The brown blob is gone. It is now a paper-stack clip with a paper-plane icon, but it is soft and blurry, and it is the lowest-detail frame in the reel. It is legible as paper.
- **D3 end card: PARTLY FIXED.** The slow push, ring and button pulse exist, but the visible change is tiny. Fine as an end card, though it does not give Motion an 8.
- **D4 true peak: FIXED.** The ebur128 `peak=true` run gives -1.4 dBFS.

## Verified OK
- The end card is the nerdlogic atom-in-brackets roundel, "nerdlogic.co", "इतिहास, हिसाब के साथ", and लाइक/शेयर/सब्सक्राइब buttons. It is not a personal photo. The tagline is the builder's wording; the creator should approve it.
- Devanagari shaping, nuktas and conjuncts render correctly in every frame I looked at.
- Overlays and captions are inside the safe zone (y < 1536, x 150-918 for text) and clear of each other. The caption sits above the dark bottom band.

## Remaining defects (with timestamps)
- N1 (Polish): at 3.5-4.6 s the red seal sits over the pen shaft and cuts it, so the overlay covers the hero subject. Move the seal to the left or lower, or place it where there is no hand or pen.
- N2 (Polish): at 55-57.5 s the "हाथ से लिखा" micro-text is tiny and touches "संविधान". Enlarge the seal, or drop the micro-line.
- N3 (Realism/Motion): slot 20 (50-52.5 s) is a blurry paper-stack clip. It is off-topic for "writing" and untagged. If it is a stock or AI clip, say so.
- N4 (Motion): the end card at 57.5-60 s is only a subtle push and pulse.
- N5 (Voice, cannot verify): g8 coverage 0.935 is at the gate edge, and the proper-noun ear-check by a Hindi speaker is outstanding.
- N6 (minor): the bottom ~20% of the frame is an empty dark band for the entire reel, so the footage reads slightly letterboxed.

## Single blocker
The voice has never been heard by a human, plus the slot 20 / end-card softness holding Motion, Polish and Realism at 7. Neither Voice nor Motion can be raised to 8 by me from data.

## Exact fixes
1. **Voice:** a Hindi speaker listens once to g3, g5, g7, g8 and g9 for the names and numbers above. Re-roll only a failing group with `RETRY=gN python3 voice/build_voice.py 1.0`. Never speed up.
2. **N1/N2 (no re-roll):** in the seal CSS, move the 3.0-5.0 s seal to the top-left (x ~170-330, y ~220-380) so it clears the pen. Enlarge the final seal to ~1.25x and delete the micro-line, or put it at 1.5x its present size with a 14 px gap above "संविधान".
3. **N3 re-roll prompt (slot 20, to the Drive folder "Samvidhan haath se likha / grok clips" as `shot20_reroll.mp4`):** "Vertical 9:16, 6 s, photoreal, sharp focus. Close-up of a friend's hands holding a smartphone, thumb tapping the paper-plane share icon, behind it a desk with a handwritten page in blue-ink calligraphy and a dip pen on an inkwell. Soft warm window light, slow gentle push-in. Five fingers per hand, no readable text, no morphing, no liquids, no logos." Tag it "प्रतीकात्मक AI दृश्य" if generated.
4. **N4:** give the logo roundel a slow 6-8% scale push with a visible gold glint sweep every ~1.5 s, and stagger the three button pulses.

After steps 1-4, Motion, Polish and Realism at 8 are plausible, and the reel would then be shippable.
