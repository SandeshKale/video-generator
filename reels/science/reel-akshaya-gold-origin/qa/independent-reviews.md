# Independent reviews (fresh reviewer agents, read-only, 24 Dec 2026)
Neither reviewer could hear audio; Voice and Mix are judged from `audio/narration_qc.json` and `qa/earshot.txt` only.

## Review 1 — revision 2 (the cut that had been self-scored all-8)
Hook 6 · Story 6 · Motion 7 · Voice 6 (unheard) · Mix 7 (unheard) · Polish 6 · Realism 6 — **FIX THEN SHIP**.
Blockers/should-fix found: the line "वो सोना गैस के बादल में बिखरा, उसी से सूरज और धरती बनी" read as if the 2017 collision made our Sun and Earth; "एक से सैकड़ों पृथ्वियाँ" blended two different NASA figures; hook "बड़ा हिस्सा" flat vs LIGO's "about half"; first 3 s only a dark ring; blue→red bar mismatched the footage; Earth clip hard rectangle; tag/plate overlaps; ghosted coins; Devanagari wording nits.
First-hand source corrections (see research/sources.md): India household gold is ~31,000 t (WGC), not 25,000 t; HEASARC's "≈1 Earth mass" is a maximum for gold only; NASA credit is "NASA's Goddard Space Flight Center/CI Lab"; SVS 12740's page title is "Doomed Neutron Stars Create Blast of Light and Gravitational Waves".

## Review 2 — revision 3 (after voice re-takes g1/g3/g5/g6/g7 and page fixes)
Hook 6 · Story 6 · Motion 7 · Voice 6 (unheard, not cleared) · Mix 7 (unheard) · Polish 6 · Realism 6 — **FIX THEN SHIP**.
Verified fixed: 31,000 t (voice+screen), "शायद" + LIGO attribution, collision plate present, feathered Earth, labels "चित्रण"/"≈", NASA credit, plates moved.
Still open at review time (some addressed in the final mini-batch, which was NOT re-reviewed): ghosted coins (re-encoded without frame blending afterwards), the yield bar drawing one continuous band (now two separate markers), the 2017 kilonova clip reused under the "old collision" chips (tag now says "उदाहरण: 2017 की टक्कर"), small low-contrast sub-lines (enlarged to 27–30 px), weak hook flash, empty ring at 52–54 s, magnetar scene flat; "तारे अंदर लोहे तक" overstated (s-process); g2 3.57 w/s at the cap; "टक्कर/सोना/टूटता" heard oddly by Whisper (maybe noise; needs a native listen); no collision→neutron-rain link line; "पर बहस जारी है" lacks an antecedent; caption lacked the clone disclosure (added).


## Independent review 3 (rev 5, delivered reel.mp4, fresh agent, 25 Dec 2026): FIX THEN SHIP
Scores: Hook 7, Story 7, Motion 7, Polish 6, Realism 7. Voice 6 (7 if earshot launch-grade is accepted as the audio gate), Mix 6 (8 if accepted). Audio not heard.
Verified fixed: g2 hedge ("कोर में"); g8 has its own antecedent; stamp clear of the 197Au plate; end-card streak smooth; Earth right edge ~x915; scene-5 artwork labelled CG; merge now visible (peanut contact 14.7-14.9 s).
Still open (reviewer):
- Merge flash peaks ~0.8 s after "टकराए" (15.4-15.6 s), is clipped to a hard band with a vertical seam, and the wave panel flashes grey (code + clip re-cut).
- Recap cards (52.1-53.6 s) are ~24 px, leave before the end card and the lower half is empty (code).
- Tiny text (chip at 19 s, hook source line, "माना जाता है", ring-plate sub-text) unreadable at 360 px (code).
- Coin scene caption sits on bright coins without a scrim; coins touch the ASSAY header at 38 s (code).
- Hook payoff at 3 s is a small dim glow (code + footage).
- Voice g6 states "old collision gold formed the Sun and Earth" flat; closing "वो तारों की राख है" and recap headline "आपकी अंगूठी तारों की राख है" overstate (should say "का सोना शायद ...") (voice re-take of g6 and g9 + text).
- Mix: earshot launch-grade 91 % but salient-hit density 2.00/s (limit 1.86); voice over music median 18.7 dB, p10 13.4, min 8.8 dB (13 dB target missed after the sub drone was added); collision SFX faint by design (ducked).
- Nits: "धीरे-धीरे", "प्रकाश-वर्ष" consistency; narration_qc.json g2/g8 were stale in the review pack (regenerated afterwards).
User listen needed: कोर, टूटता, न्यूट्रॉनों, मैग्नेटार, the CTA brand, the pause before "सोने" in g2.

## Independent review 4 (rev 6, delivered reel.mp4, fresh agent, 25 Dec 2026): FIX THEN SHIP
Scores: Hook 7, Story 7, Motion 7, Voice 7 (7 on either rule), Mix 7 strict / 8 if the earshot launch-grade verdict is accepted as the gate, Polish 6, Realism 7. Audio not heard.
Verified fixed: merge flash now within ~0.15 s of "टकराए" (14.43-14.5 s); wave panel no longer grey; recap cards at ~38 px held until the end card; caption and header legible over the coins; hook shock ring + warm wash at 2.6-3.3 s; g6/g9 hedged in the voice, recap headline and caption; fact check clean apart from two unsourced lines (g2 iron limit = standard physics; g6 old-collision -> gas cloud -> Sun+Earth, hedged "माना जाता है").
Still open (reviewer):
- Magnetar plate: second line "कम से कम" is cut off by the plate bottom at 48-50 s (code).
- Many labels are 18-24 px and unreadable at phone size: "दो NASA पन्ने, अलग-अलग अनुमान" (the hedge), kilonova bar labels, "भारत के घर · WGC", Au-197 chip, p/n counter labels, "तरंग का चित्रण" (code, raise to >= 30 px).
- Lower 35-45 % of the frame empty in 0-5 s, 9-17 s and 29-35 s; recap has a ~350 px void under its headline (code).
- Merge flash still band-clipped in the cyan band, white core cut at the band bottom (code: fade or full-frame bloom).
- Scene-5 Sun+Earth artwork is a flat ball with a tiny Earth sprite and a faint clip rectangle (new render or accept as labelled artwork).
- Motion: recap cards sit still ~2.5 s; motion gate 3 windows at 1.36-1.49 (16.6-17.1 s, 34.9 s).
- Mix: earshot launch-grade 91 % with one major (salient hits 1.98/s vs 1.86; narration alone 1.77/s); realness 0.71.
- Nits: right-edge overruns of 3-7 px past x 918 at 2.7, 4.5, 9.9, 18.8, 24.0 s (the overlay lint reports 0 at its own measuring points); stray "CG रेंडर" tag on the end card; "27 दिसंबर" not in the source pack; Hindi caption far over the 300-700 character template; magnetar line voiced as plain fact rather than attributed to a 2025 study.
User listen needed: न्यूट्रॉन, प्लैटिनम, मैग्नेटार, पृथ्वियों, the date line, the closing "नर्डलॉजिक डॉट सी ओ".

## Independent review 5 (rev 7, delivered reel.mp4, fresh agent, 25 Dec 2026): FIX THEN SHIP
Scores (strict): Hook 7, Story 7, Motion 7, Voice 7, Mix 7, Polish 6, Realism 7. If the channel's earshot launch-grade verdict (91 %) is accepted as the audio gate: Voice 8, Mix 8. Audio not heard. (The voice-over-music figures are in audio/mix-report.json: median 24.7 dB, p10 19.2, min 13.5.)
Verified fixed: magnetar text fits its plate (48.1-49.5 s); hook shake vertical-only (tag x constant 150-151); kilonova bar, WGC label, Au-197 chip, wave label readable; hook panel, full-height NASA band, nebula art and recap cards fill their areas; warm wash at 14.63 s present.
Still open (reviewer):
- Merge flash still reads as a slab truncated at ~y 700 and ~y 1200 for ~0.15 s at 14.40-14.55 s (code: full-frame bloom instead of a band).
- Magnetar plate now hides the right half of the glow and field lines (move/shrink/translucent).
- Nebula: hard vertical seam at x ~1018 where the dot cloud is cut off; dots spill into the caption band to y ~1550; reads as noise rather than a gas cloud (RE-ROLL as code/render).
- Earth bar panel: "1000" tick touches the panel edge (x ~921); hedge label "दो NASA पन्ने, अलग-अलग अनुमान" still dim grey; nucleus counter "197" has no label; "न्यूट्रॉनों की बारिश" still dim.
- Static stretches 16-18 s and 24-28 s (motion gate window 1.40 at 17.1 s unfixed).
- g1, g2, g6, g7, g8 run 3.4-3.5 words/s (cap 3.6); the Akshaya Tritiya tie is never spoken; g7 packs three unrelated facts (voice re-take).
- Unsourced: g2 iron limit (textbook, ignores the s-process), g6 gas cloud/Sun/Earth step (hedged).
- User listen: g9 Whisper heard "शेर/करे" (possible "शेयर" mispronunciation), g2 "कौर" for "कोर", the CTA "नर्डलॉजिक". Verify the WGC 31,000 t attribution before posting.

## Independent review 6 (rev 8, delivered reel.mp4, fresh agent, 25 Dec 2026): FIX THEN SHIP
Scores (strict): Hook 7, Story 7, Motion 7, Voice 7, Mix 7, Polish 6, Realism 7. If the earshot launch-grade verdict (91 %) is accepted as the audio gate: Voice 8, Mix 8. Audio not heard. Voice over music median 24.7 / p10 19.2 / min 13.5 dB (mix-report.json).
Verified fixed: merge flash is a soft rounded glow, no slab (14.43-14.6 s; residual: faint vertical strip in the core, a 5-frame big-small-big flicker, caption briefly washed out); labels ("1000" tick inside its panel, hedge label bright and clear of the HEASARC line, "कुल 197", brighter "न्यूट्रॉनों की बारिश").
Partly fixed / open (reviewer):
- Gas-cloud/Sun/Earth scene (29.6-35 s): no seam now, but at 29.6-31.3 s the cloud spans x 10-1070 (outside the safe zone, clipped at the frame edges), lower dots sit behind the caption (y 1380-1480), the Sun has a torn horizontal band at 34.9 s, the Earth is a tiny clipped sliver at the right edge (code: mask to x 150-918 and y < 1330, fix the Sun disc, enlarge the Earth).
- Magnetar plate: reads as an opaque dark box over the right half of the star's glow at 48.5 s even at 50 % alpha (code: move to lower left or lower alpha).
- Recap and end-card lower halves empty; "प्रकाश वर्ष" orphan wrap (code layout).
- Earth scene near-static 24-29 s (add a travelling highlight/pulse); Goddard band appears ~0.5 s after "सैकड़ों".
- Nucleus counter "Fe 26 p + 171 n" is physically wrong (neutron drip) and only tagged "CG model": label it schematic.
- Captions sit over busy art at 7 s, 14.5 s, 38 s.
- Quietest stretches by frame difference: 24-29 s (~2.8), 33-35 s, 46-51 s (2-4).
Unchanged blockers (user/new voice): human listen (कोर, टूटता, न्यूट्रॉन, the CTA brand); earshot major (hits 1.98/s vs 1.86); Akshaya tie unvoiced; g7 packs three facts; g3 "उसकी गुरुत्वीय तरंगें" ambiguous; tagline draft; "27 दिसंबर 2004" untiered; 31,000 t attribution.

## Independent review 7 (rev 9, delivered reel.mp4, fresh agent, 25 Dec 2026): FIX THEN SHIP
Scores (strict): Hook 7, Story 7, Motion 7, Voice 7, Mix 7, Polish 7, Realism 6. With the channel rule (earshot launch-grade = audio gate): Voice 8, Mix 8. Audio not heard.
Verified fixed: gas-cloud scene inside the safe zone (no seam, no dots behind caption, Sun pulses, Earth unclipped; cloud ring overshoots 918 by ~10 px, Earth limb ~935 at 34.5-35.2 s); magnetar plate no longer hides the glow; recap cards moved and "प्रकाश-वर्ष" on one line; nucleus tag "योजनात्मक चित्र (गिनती सांकेतिक)"; caption halo; merge flash is an acceptable bloom; labels, "कुल 197"; Earth-scene sweep (subtle) and Goddard band aligned to "सैकड़ों".
Open (reviewer):
- Human listen (शेयर, नर्डलॉजिक डॉट सी ओ, सत्रह अगस्त, मैग्नेटार; pitch jump 131-136 Hz on g6/g8 vs 152-156 Hz on g2/g3/g5; g2 0.70 s internal silence).
- Earshot salient-hit density 1.98/s vs 1.86 (soften 6-8 SFX by 3-6 dB; 40-44 s and 56-60 s windows score synthetic).
- Blue-to-red marker at 20.5 s crosses "चित्रण"; magnetar ring (x 5-1075) crosses the SGR date line at 44.5-46 s; hard rectangular wipe edge at 23.3-23.5 s; sparse 33-35 s frame; empty lower halves of recap/end card (y 1100-1350); faint scrim edge behind the frame-0 headline.
- Story: voice says "लाल हुई" at 18-22 s over blue-phase footage (label says so); 31,000 t / "अक्षय" link and the unvoiced Akshaya tie are script items; g7 packs three facts.
- Realism 6: Sun and gas cloud are flat glow discs and flake confetti; needs real volumetric/Blender gas or new footage.

## Independent review 8 (rev 10, delivered reel.mp4, fresh agent, 26 Dec 2026): FIX THEN SHIP
Scores (strict): Hook 7, Story 7, Motion 7, Voice 7, Mix 7, Polish 7, Realism 6. With the channel rule (earshot launch-grade = audio gate): Voice 8, Mix 8. Audio not heard.
Verified fixed: marker under the bar title (20.6 s); magnetar ring capped (x ~195-885 at 45.5 s, clear of the SGR line); end card balanced (y 530-1235, logo is the atom-bracket mark, held 7.5 s); frame-0 scrims soft, no rectangle. Gas-cloud scene only partly fixed (inside the safe zone, still sparse and flat). SFX gain cuts did not change earshot hit density (2.00/s mix, 1.77/s narration alone): the major comes from the voice takes.
Remaining (reviewer): grey whole-frame wash ~45.0 s (tint or shorten); nucleus spheres under the caption at ~4.5 and ~8 s; "1000" tick ~x920 (shift panel 5 px); stray "CG रेंडर" tag on the end card; gas cloud/Sun flat (needs volumetric render/footage); g1 "बड़ा हिस्सा" vs on-screen "≈ आधा" (script/re-take); caption.md far over the 300-700 character template.
User-owned: human listen; draft tagline; 31,000 t attribution; "27 दिसंबर 2004" untiered; unvoiced Akshaya tie; g7 re-take; voice pitch jump between takes.
