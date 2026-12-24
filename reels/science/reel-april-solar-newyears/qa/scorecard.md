# Scorecard — April solar-new-years reel (self-scored: this assignment forbade sub-agents, so there is NO independent reviewer; scores are mine and strict)
Delivered file `reel.mp4`: 1080×1920, 30 fps, 60.000 s, stereo, 13.2 MB, −14.0 LUFS, true peak −1.8 dBTP (file −1.4 dBFS post-AAC). Footage = 12 PLACEHOLDER proxies (procedural glow, labelled on frame) — **no real clip exists yet, so nothing here is shippable.**
| axis | score | why |
|---|---|---|
| Hook | 6 | frame 0 composed (headline + caption, voice from 0.0 s, hook 2.0 s, five-names payoff at 2.3 s); but the picture is a placeholder glow, not a sunrise |
| Story | 8 | open loop (why 14 Apr not 20 Mar) → 24° wobble → drift → lunar exception with the ±1-day caveat → callback + comment ask; loop to opening frame |
| Motion | 5 | overlays/strip/chips move on words and end card rays rotate; motion gate still 26 windows <1.5 (min 0.97 at 23.4 s) because the footage is a slow placeholder; real clips owed |
| Voice | 7 | OmniVoice clone of the liked ref take; Whisper coverage 0.947–1.0 on all 14 groups (gate 0.93–1.08); every group ≤3.6 words/s (3.14–3.59); **deviation: speed 1.0 could not reach ≤3.6 w/s on 7 groups, so g4,g4b,g8,g9,g10,g11,g11b were generated at 0.82–0.93** (never sped up); earshot realness 0.78–0.81 on the mix; no human listen done (earshot trusted per ruling) |
| Mix | 7 | earshot critique "close" (85 %, 0 critical, 2 major: final moment −4.1 LU below body, salient-hit density 1.88/s); voice over bed median 18.8 dB, p10 12.3, min 1.8 dB (below the 13 dB target on a few soft-word windows); music presence 75 % |
| Polish | 7 | safe zones respected, plain 40 px captions, chips fixed after a frame check; end card verified by eye: nerdlogic atom-bracket logo, nerdlogic.co, LIKE/SHARE/SUBSCRIBE; PLACEHOLDER banner sits in the IG-UI zone (intentional, to be removed with real clips) |
| Realism | 2 | no footage; placeholders are explicitly non-photographic |
**Shippable: NO.** Single blocker: the 12 clips (`qa/reroll-prompts.md` = exact Grok prompts, save as april01..12.mp4). Then: run `scripts/semantic_clip_qc.py clips/`, review, keep only PASS, copy to site/v/*.webm (VP9), re-render.
Not done / limits: Devanagari proof was by eye on frames (cover + 24-slot contact sheet), no automated audit; the Vishu/Pohela Boishakh/Bihu 14-vs-15 split is not voiced (caption says 14–15); Hindu-calendar claims are tier B (search only).
Drive folder: none exists for this reel and I could not create one; prompts are in `qa/reroll-prompts.md` in the branch.
