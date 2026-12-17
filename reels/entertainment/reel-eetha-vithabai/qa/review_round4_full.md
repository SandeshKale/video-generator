# Independent review, round 4: reel-eetha-vithabai / reel.mp4

Method: 84 full-size frames of the delivered reel.mp4 (t=0.0, every second 0-10, every cut/wipe, mid-scene, end card, 59.9 s), 8-frame phone strip, per-second frame-diff, ebur128 + loudnorm on the file, cover.png, caption.md, voice-gates.md (Round 4), visual-round4.md, mix-report.json. I cannot hear audio: Voice and Mix are scored from numbers/ASR evidence only, no credit for audition.

File: 1080x1920, 30 fps, 60.00 s, stereo, 86.3 MB, loudnorm -14.03 LUFS, TP -1.96 dBTP (ebur128 -13.8). PASS.

| Axis | Score |
|---|---|
| Hook | 8 |
| Story | 8 |
| Motion | 8 |
| Voice | 7 |
| Mix | 8 (numbers only) |
| Polish | 7 |
| Realism | 7 |

Verdict: NOT shippable under every-axis >= 8. No sensitivity blockers.

## Round-4 changes verified on the delivered file
- Hook: frame 0 is a bright face close-up, ticket "एक ‘ना’ के पीछे की वजह?" (not the caption words), "कहा जाता है" chip from 0.0 s, eyes sit below the ticket at 0-2 s. Second beat (blue-saree dancer, "क्यों?" stamp) at 3.0 s. LANDED.
- Ticket vs faces at 6.5 s (ईथा ticket above the dancers, सिनेमा chip on bodies), ~26 s (house ticket above the dancer): LANDED. 
- Teal ox horns 16.5-19.8 s: now natural cream/white. LANDED.
- Re-cuts: g8 split screen (ghungroo feet vs film camera, no people) 34-40 s LANDED; court beat on camera shot 40-43 s LANDED; tanpura crowd only on "भीड़ रुक गई" 21.3-23 s LANDED; dholki 19.8-20.5 s and ghungroo 20.5 s match the words LANDED (the dholki shot is already on screen ~19.0 s, about 1 s before the word; nit).
- Chip 10.7+: teal "कहा जाता है" over तमाशा सम्राज्ञी. LANDED. Cast chips (8.3-10 s) sit on the person-free camera shot.
- Stamp overshoot: no x<150 pop seen in sampled frames.
- End card: nerdlogic atom-bracket logo ring (site/profile.jpg verified by eye = logo, no personal photo), nerdlogic.co, LIKE/SHARE/SUBSCRIBE; clean.
- Box office chip: ₹91.50 करोड़, 11 दिन, "स्रोत: Sacnilk, 15 दिसंबर", counter lands at ~14.9 s.
- Sensitivity: no Maatrubhumi on screen/caption (only in script.md's "not used" note), no Nana Patekar, no performer captioned as Vithabai/Shraddha, all life claims chipped, both sides, "कोई फ़ैसला नहीं", court "रिलीज़ नहीं रुकी / अंतिम फ़ैसला बाक़ी". No legible garbled lettering (arch shot not visible).
- Text: Devanagari proofread on frames; no typos found (गईं, ग़लत, फ़िल्म, रिलीज़ OK).
- Cover: 3 words, ईथा fully inside ticket, logo chip bottom right. Hashtags exactly 5. FB caption 181 chars. Alt text 902 chars.

## Blockers
None (sensitivity, legal, format all pass).

## Should-fix (what stops 8s)
1. POLISH (stopper): ticket on a face again at 44.5-46.8 s. "लोक कलाकार की कहानी, कौन कहेगा?" ticket (y330-510) covers the dancer's brows and left eye at 46.0 s and 46.7 s as the close-up drifts up (same shot as the hook). Fix: shift this clip's crop down/offset ~150 px or lift the ticket, so eyes stay clear. Round-4 claim "tickets no longer cover faces" is not true here.
2. POLISH: clip edges visible. Dark purple vertical strip at the right edge x>~1030 during the camera/gate shot 10.5-13.4 s (frames 11.0, 12.0, 13.0, 13.2) and dark strip at left x<~165 on the tanpura crowd 21.3-22.9 s (frames 21.5, 22.6). Looks like the crop window panned past the source edge; scale the crop up slightly or clamp the pan.
3. REALISM (stopper): AI face smearing on people. 3.0-3.3 s (dancer: doubled nose/moustache ghost, dark mouth), 24.0 s (middle dancer: double eyebrows/eyes smear), 26-28.5 s (stage dancer: lopsided dark-patched smile). Readable at phone size as "AI-warped faces". Hook close-up (0-2 s, 44-47 s) is clean. Fix: choose windows or crops away from the smeared frames (e.g. crop to bodies at 24 s, a back/side-view dancer for 26-28 s) or flag a re-roll of s22 and the village-stage clip. Soft 480x854 upscale remains (disclosed). Physics/contact otherwise good: ghungroo feet on dusty ground, cart on track, ox horn fixed, chai table.
4. VOICE (stopper = no audition): all 11 takes coverage 0.96-1.02, 2.47-3.56 words/s, speed 1.0, no time-stretch; घुंगरू now written the same by two ASRs, ठुकराया and nerdlogic.co heard correctly by large-v3. But average ~3.4 w/s is brisk (repo reference 2.7-2.9) and the three flagged words were never heard by a person. I cannot award 8 without that; one human listen would clear it.
5. caption.md is stale: STATUS dated 15 Dec, Open item 3 still says the shipped ghungroo take is "the best of 8 tries" (now alt take 2, Round 4). Update before posting.

## Nits
- Dholki shot appears ~19.0 s, about 0.8 s before the word ढोलकी and its chip (20.1 s).
- Right-rail: end-card SUBSCRIBE button pulses to x≈927 (>918) at 56 s; makers' ticket right edge ≈918 at 36-42 s (borderline).
- Hook close-up shot (s07) is reused at 44-47 s; different crop, acceptable.
- 3.2 s hook ticket fades semi-transparent while the caption is up (0.3 s transient); 53.2 s tagline fades in (transitional).
- Bottom ~24% of every frame is empty scrim (correct for IG UI).
- Phone-strip: reads clearly at 360 px; captions legible, tickets not crowded.

## Motion
Per-second mean frame diff 4.1-46.6 (lowest: end card 54-60 s at 4-8, acceptable); no dead second. Counter, route dot, snow, wipes, parallax.

## Single items stopping 8
Polish: ticket on the dancer's eyes at 44.5-46.8 s (plus clip-edge strips). Realism: smeared AI faces at 3.0, 24, 26-28.5 s. Voice: pronunciation/pace unauditioned. Hook, Story, Motion, Mix reach 8.
