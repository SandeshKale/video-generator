# Azad clip gates (read-only audit)
Method: ffmpeg 120x214 gray frame-diff per second (no frozen stretch >1 s in any clip; lowest per-second mean 1.74), fps=2 contact sheets, extra 6-12 fps sheets for 20 and 22, full-size frames 20@0.3s and 02@4s.

| Clip | Motion | Text/logo | Person/face/weapon | Physics/contact | Artifacts | Verdict | Safe window |
|---|---|---|---|---|---|---|---|
| 01 courtroom push-in | ok | none (coat of arms is a crest, no letters) | none | ok | none | PASS | 0-6 |
| 02 jail cell | ok (low, 2.3) | none readable | none | ok, light patch + bed shadow consistent | none | PASS | 0-6 |
| 03 high bench | ok | none | none | ok | none | PASS | 0-6 |
| 05 fields dawn | ok | none | none | ok (power line enters/leaves, plausible) | none | PASS | 0-6 |
| 07 pen on lined paper | ok (ends 1.7, no freeze) | none, lines are blank | none | pen shadow/contact ok | none | PASS | 0-6 |
| 09 park bench | ok | none | none | ok | none | PASS | 0-6 |
| 12 marigold garland | ok | none | none | ok | none | PASS | 0-6 |
| 14 tricolour | strong | none (Ashoka Chakra only, not text) | none | cloth plausible; chakra wobbles naturally in folds | none | PASS | 0-6 |
| 15 stone library | ok | none | none | ok | none | PASS | 0-6 |
| 17 lit diya | ok | none | none | flame behaves, flicker spikes at ~0.25/0.45 s are natural | none | PASS | 0-6 |
| 20 students from behind | ok | none | FAIL: lead student's face/profile (cheek, eye, nose) visible 0-~1.7 s, plus a foreground arm/hand at left edge | feet grounded | none | FAIL | 1.8-6.0 clean (backs of heads only) |
| 22 courtroom echo | ok | none | none | ok | FAIL: ~0.5-1.6 s morph/ghosting between jury-box view and pews view, double-exposed benches, torn finials and rails | FAIL | 1.7-6.0 clean |

## Re-roll list: 20, 22
(Alternative: use 20 trimmed to 1.8-6.0 and 22 trimmed to 1.7-6.0; each leaves 4.2-4.3 s. Re-roll only if full 6 s is needed. No retiming/speed-up of the clip.)

**Shot 20 prompt:**
Photorealistic handheld video, a group of students walking away from the camera along a sunlit tree-lined campus path, seen strictly from directly behind, every head facing away and turned forward, no faces, no profiles, no one turning around. Backpacks and backs only, feet clearly touching the path, natural walking motion with consistent dappled light and soft shadows. Camera follows slowly at a steady distance, gentle motion throughout 6 seconds. No readable text, logos, signs or numbers, no hands reaching into frame, no weapons, no recognisable real person.

**Shot 22 prompt:**
Photorealistic locked single continuous shot, a slow smooth dolly forward down the centre aisle of an empty old courtroom toward the empty judge's bench and crest, warm light through windows, wooden pews and floor. One uninterrupted camera move from start to end, no cut, no dissolve, no morphing between rooms, straight architecture lines stay rigid. Subtle drifting dust in the light for continuous motion. No people, no readable text, no letters, no logos or digits, no signage, no weapons.
