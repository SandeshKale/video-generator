# Devanagari lexicon expansion, round 2 (19 Dec 2026)

**Update 20 Dec 2026: Sandesh accepted all nine decisions (D1–D9). The rules file and guide now carry them as house rules.**

Staging, research and QA draft only. Nothing voiced, rendered, posted, merged or uploaded. Not a sign-off: no reel is called ship-ready by this.

## 1. Decision-ready summary

**Verdict:** the slate's Devanagari is clean at the glyph level and mostly consistent. The real gaps are five house-style splits (brand line, register, क़, AI label, handle) and three hard errors. The lexicon now covers all nine areas asked for and comes with a lint the Tue 22 Dec session can run on any reel.

**Top fixes (no decision needed):**
1. Union Budget g6 voice: पुराने कर्ज़ का ब्याज was heard as "कर्च का भ्याज" (audio/qc3.json). Re-voice g6 as पुराने कर्ज़े का इंटरेस्ट; subtitle stays कर्ज़ का ब्याज. (C6)
2. Kalpana opening plate site/index.html:195: अंतरिक्ष गई। → अंतरिक्ष गईं। Build from the staged revision's script.json, which already fixes the गई/पाई subtitles. (C1, C2)
3. Every Feb script and Kalpana show the brand in Devanagari in the subtitle (नर्डलॉजिक को); the subtitle should read nerdlogic.co. Perihelion and Quadrantids still show नर्डलॉजिक डॉट को on screen. (BR-1, BR-5)
4. Number and punctuation slips on rendered reels: Quadrantids 147,600 → 1,47,600, 0.6 % → 0.6%, KM/H → km/h; Perihelion झुकाव ? → झुकाव?, जन → जन.; Samvidhan ... → …; Union Budget ₹ 0 → ₹0.
5. Love & War g9 आप किसके साथ हो → हैं (voice re-take), and Makar units 10h 19m → 10 घंटे 19 मिनट.
6. March top-8 drafts: `cap` holds chip lines, not subtitles as in Jan–Feb, so the build session must decide which field drives March subtitles before the first March build; their caption drafts end Hindi sentences with "." instead of "।". (C19, C21)

**Decisions (all accepted 20 Dec 2026):**

| # | Decision | Recommend | Why |
|---|---|---|---|
| D1 | Brand line | Voice says नर्डलॉजिक; screen shows nerdlogic.co, no को after it | Matches the 8 unvoiced Feb scripts; "डॉट सी ओ" adds 2 words and would push Samudra (164) over the 165-word gate |
| D2 | Register and CTA verb | आप + बताइए / भेजिए / सब्सक्राइब कीजिए | Feb scripts already use कीजिए; Jan reels mix आप with बताओ / भेजो |
| D3 | Nukta on क | Plain क: करीब, मुताबिक, कीमत, वक्त (keep ज़ फ़ ख़ ग़) | करीब is used 70 times and मुताबिक 30; क़ appears in only 8 words. Also settles the hook library's करीब vs क़रीब: करीब, no change |
| D4 | Kalpana | गईं / पाईं throughout | respectful plural already used everywhere else in the reel |
| D5 | Units in subtitles | words (किलोमीटर) in subtitles, symbols (km/s) only in chips | subtitles mirror the voice |
| D6 | Time in Hindi lines | सुबह 8:03 (IST) | instead of 8:03 AM IST |
| D7 | Em dash in subtitles | none; comma or colon | Quadrantids has 10 |
| D8 | Instagram handle | one handle everywhere (memory says @sandesh.explains) | @sandesh_explains and @sandeshexplains both appear |
| D9 | AI label | AI दृश्य · सांकेतिक (+ असली कलाकार / फ़ुटेज नहीं where needed) | five variants on the slate now |

For reels already voiced, style decisions (D1–D3) change subtitles and on-page text only; the voice keeps its words. Voice re-takes are listed only for real errors (Union Budget g6, Love & War g9, optional Makar s7b).

## 2. Files, branch and links

- Branch `claude/devanagari-lexicon-2026-12-19` (from main 3f29feac; main is not changed):
  - `docs/HINGLISH-PRONUNCIATION-LEXICON.md`: main's voice lexicon kept as Part 1; Part 2 added (sections 1–14: preferred spellings, nukta, anusvara/chandrabindu, honorifics and agreement, numbers/dates/units, loanwords and acronyms, names, science terms, brand and CTA, punctuation, line breaks, common-error pairs, open decisions).
  - `docs/devanagari-lexicon.json`: the same rules in machine-readable form (77 spelling entries, 6 voice-only swaps, 27 patterns, line-break lists).
  - `tools/devanagari_lint.py`: `python3 tools/devanagari_lint.py <reel folder>`; reads script.json B/cap, site/, cover.html, caption.md, sources-comment.md.
  - `staging/devanagari-lexicon-2026-12-19/CROSS-CHECK.md`: 183 lint findings across 15 reel branches, the Kalpana revision, evergreen 1–10 and March top-8, each with the line as it is, the exact correction, rule and action; plus 21 hand-checked items (section C) and what was not checked (section D).
- Drive "grok clips": `devanagari-lexicon-2026-12-19.md` (guide + cross-check in one file).
- Project folder: `reel-qa/devanagari-lexicon-2026-12-19/` (same files).
- Reused: this morning's proofread doc https://claude.ai/artifact/Rz7W2amFdmDpUJPdFccQ72

## 3. Next action, owner, when

| Action | Owner | When |
|---|---|---|
| Pick D1–D9 | Sandesh (director) | done 20 Dec: all nine accepted |
| Check the live Instagram handle is @sandesh.explains before changing end cards (D8) | next Code session | Tue 22 Dec, with the first re-render |
| Merge this branch to main | next Code session | Tue 22 Dec 07:30 IST, first |
| Run `tools/devanagari_lint.py` on every reel before render; apply CROSS-CHECK sections B and C | next Code session | Tue 22 Dec, per reel, before render |
| Re-voice Union Budget g6 and Love & War g9 | next Code session (voice) | Tue 22 Dec, before those renders |
| Settle the March `cap` field (chips vs subtitles) and apply the March rows | next Code session | before the first March build |
| Lint evergreen 11–20 and the April scripts when they are picked | Duet (QA) | when picked |

## 4. Blockers and risks

- Rendered Jan reels (Perihelion, Quadrantids, Golmaal, Makar, Love & War) need a re-render for any on-screen fix; nothing here is fixed in place.
- The lint is a report, not a gate. It does not shape text with the fonts or look at frames; new strings still need the frame check.
- Voice findings rest on a transcriber (Whisper), not a human listen.
- March top-8 landed during this task (18:05 UTC) and is included; April is a slate only; evergreen 11–20 (landed 18:06 UTC) is outside this task's scope.
- ~/nerdlogic-content (COORDINATION.md, SESSION-RULES.md) is not reachable here.

## 5. Reused vs new

- **Reused, not redone:** this morning's proofread table (rendered-frame and HarfBuzz checks, ~40 findings; its IDs are cited in CROSS-CHECK section C), main's pronunciation lexicon (kept as Part 1), the per-reel lexicon.json files on the Feb branches (names), the Feb staging README, the cover-redesign and hook-library notes.
- **New:** the style guide (Part 2), the JSON rules and the lint, the cross-check of 16 reel folders, 10 evergreen scripts and 8 March scripts, the Union Budget g6 transcript evidence, the AI-label and brand-line inventories.
- **Skipped as duplicate:** frame review and font shaping (done this morning), fact checks (January fact recheck), cover wording (cover redesign thread), hook-library re-scoring.
