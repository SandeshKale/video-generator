# Final invitation video: QA record (26 Dec 2026)

File: `final/harshal-kajal-wedding-invitation-final.mp4` (not committed)
58.000 s, 1080x1920, 30 fps, H.264 High ~9.07 Mb/s + AAC 48 kHz stereo ~260 kb/s, 67,385,372 bytes
sha256 `fac6c586fa32597705d12c5b6504a426402fe977a721d0c8e9525683ca1b1ff1`
Share copy (two-pass, SSIM 0.967 against the above): 29,478,485 bytes,
sha256 `cf575fac73248cc145bc2a30232708c0c47c6a1c8c12c0bde14397fa693dd47a`

| Check | Result | Evidence |
|---|---|---|
| Wording | pass | footage/verify-footage.json: every scene matches brief-text.json |
| Devanagari at 1:1 | pass | every text page cropped from rendered output; matras clear of the ornament |
| Clips | 11/11 PASS | qa/semantic-qc/ (vision review by Claude; shot11 judged on 0-3.4 s) |
| Faces and bodies | no regeneration | footage is resampled, slow-dollied, sharpened and colour graded only |
| Phere partition | none | 16 frames across the scene in the final file |
| Motion | pass | no near-static frames; largest frame jump is a dissolve; decode clean |
| Audio | pass | -14.2 LUFS, -1.3 dBTP, no silences or clipped samples; earshot gate PASS (launch-grade) |
| Overlay verifier | pass | tools/verify.py |

Not done: no person has listened to the mix; likeness to the real couple is for the family to judge (the clips are AI generated).
Known: some supplied clips carry a small "Grok" corner mark; four are low resolution (416x736) and look softer.
