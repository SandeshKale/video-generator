# IPL 2027 mini-auction — "पैसों का मैच?" (nerdlogic.co · Shastra ya Science · Hindi · 60.00 s)
Story in two sentences: Before the Goa auction one team could spend ₹6.78 crore per empty place and another only ₹2.92 crore, so the same bid hits them 2.3× differently. The whole story is one division, shown as squares whose area is the rupee amount.

## Why this reel (insights)
Built from the creator's brief (13 Dec 2026): topic, verified facts, 12 clips and placeholders for the 16 Dec result. The ipl-swap-purse reel (17 Nov) is the previous IPL-money reel; this one is a different calculation (purse per slot) with a post-auction twist (top bid vs Gujarat's purse).

## Style record
`bauhaus-shapes` (runner-up `data-physical`; rejected `spreadsheet` — the clips are the picture, the numbers are shapes). Invariants kept: **shapes are amounts** (every square's area = rupees, true to scale), **construction grid draws then retracts** at each scene start, **flat opaque fills, hard edges**, few words with the number largest. Adapted: paper-colour sheets sit on full-bleed photo clips instead of a paper ground; type is Outfit/Mukta/JetBrains Mono (not Jost); captions are the plain 44 px band (creator rule).
New technique this reel: **compass-circle reveal** — each new clip is revealed inside a circle that grows from a focus point with a paper-colour ring (replaces the slab/dip wipes of earlier reels); frame 0 already composed.
Palette (meaning-coded): paper `#F4EDE0`, ink `#1A1633`, **teal = Lucknow**, **tangerine = Gujarat**, **violet = totals/averages/ratio**, **pink dashed = placeholder**, neutral grey = other teams; brand lime only on the end card.

## Benchmark to beat (`reel-dunesday`, 60 s, clip-driven)
Dunesday: slab wipes, card overlays, 12 AI clips, strap + captions, ratings 8/8/7/8/·/7/6. This reel: (1) numbers are **area-true shapes** that work on mute (two squares at 0 s, ten team squares, 7-strip division, 1 slot = 2.3 slots), (2) a new transition grammar (compass circle), (3) **placeholder-driven build** (`tools/fill.py` + `REVOICE.md`) so the post-auction version is a one-hour job, (4) captions stay clear of every shape (lint 0).

## Asset families (≥5)
1. Real photographs animated by Grok (12 clips, CC-licensed stills, labelled PHOTO + AI MOTION) · 2. Bespoke area-true data shapes (DOM, per scene) · 3. Kinetic type + plain word-highlight captions · 4. Compass-circle transition grammar + construction-grid hairlines · 5. Synth score (major pentatonic marimba bed) + earshot SFX on shape events · 6. Cloned voice (OmniVoice) · 7. Brand end card (nerdlogic logo, LIKE/SHARE/SUBSCRIBE).
Note: overlays are DOM, not Blender — the brief mandates the supplied clips ("ultrarealistic footage only"); disclosed.

## Scenes (voice-timed; clip per group)
| Group | Voice (Hindi, numbers spelled) | Clip | Picture (hero, on mute) |
|---|---|---|---|
| g1 | लखनऊ की हर जगह के लिए 6.78 करोड़। गुजरात की, सिर्फ़ 2.92। नीलामी है, या पैसों का मैच? | s01 stadium | two per-slot squares to scale (6.78 vs 2.92), "?" |
| g2 | गोवा में सबसे बड़ी बोली लगी, [खिलाड़ी/टीम/रकम — PLACEHOLDER] | s03 Goa → s02 bidder | "Goa, 16 Dec" chip → dashed-pink top-bid card |
| g3 | नीलामी से पहले, बोली के लिए कुल 295.6 करोड़ बचे थे। पर बराबर नहीं। | s05 gavel | ten team squares, Σ counter, ≠ |
| g4 | लखनऊ 47.45 करोड़, सात जगह। यानी हर जगह 6.78 | s07 coins | big teal square cut into 7 strips → one slot square |
| g5 | गुजरात 8.75 करोड़, तीन जगह। यानी हर जगह सिर्फ़ 2.92 | s09 turf | tangerine square inside Lucknow's ghost outline, 3 strips, slot square |
| g6 | मतलब एक जगह पर लखनऊ का बजट, गुजरात से 2.3 गुना। एक बड़ी बोली, प्लान पलट सकती है। | s12 seats | one teal slot = 2.3 tangerine slots (same area), 2.3× stamp |
| g7 | ये औसत है, सीमा नहीं। टीम एक सितारे पर ज़्यादा, बाकी पर कम भी लगा सकती है। | s14 crowd | seven equal bars → one star bar grows, others shrink, average line fixed |
| g8 | सबसे बड़ी बोली, गुजरात के पूरे पर्स का [X] प्रतिशत थी। सही दाम, या ज़्यादा? | s15 trophy → s17 hall | Gujarat square vs top-bid square, [X]% (placeholder) |
| g9 | कमेंट में बताओ, दोस्त को भेजो। लाइक, शेयर और सब्सक्राइब करें, nerdlogic.co | s20 chai → s22 stadium | comment card typing "सही दाम / ज़्यादा", SEND, end card |

## Honesty / caveats
Per-slot = average, not a cap; purse = bidding money, not must-spend; top bid = one player, not a team's budget; never a total slot count; Goa chip never claims the venue; clips are AI motion on real photos (credits in caption); team abbreviations only, no logos. Total ₹295.6 cr is the revised table (some outlets print 297.95).
