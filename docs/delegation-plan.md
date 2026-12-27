# Delegation: Claude / Qwen / Grok (and Muse)

Claude cannot call Qwen or Grok from this environment. Both are handled as packets: paste a prompt, drop a file at a fixed path, rerun.

| stage | owner | input | output |
|---|---|---|---|
| Research, fact-check | Qwen (manual) | `prompts/qwen_research.md` | `<project>/factpack.json` |
| Script, storyboard, shot layouts | Claude | fact pack, `docs/nishit-avatar-format.md` | `script.json`, `scenes.js`, `reel.config.json` |
| Narration | Claude (local OmniVoice clone) | `script.json`, reference take | `audio/takes/*.wav`, `audio/narration.wav` |
| Avatar motion + lip-sync | Grok (manual) | `inputs/grok_audio/*` + `prompts/grok_avatar.md` | `inputs/grok/grok_avatar_NN.mp4` |
| Captions, diagrams, composite, render, QA | Claude | all of the above | `reel.mp4`, `verify.json` |
| Delivery of prompts and files | Muse (creator's agent) | relays between Grok and the repo | as above |

## Manual steps, in order
`P=reels/tech/reel-muse-network-v4`
1. **Qwen:** run `prompts/qwen_research.md`, save `$P/factpack.json`. If a claim changes, edit `$P/script.json` and delete the matching `$P/audio/takes/<id>.wav`.
2. **Build once** (writes the narration chunks): `python3 tools/avatar-explainer/make.py $P`
3. **Grok:** for each `n` in `$P/inputs/grok_audio/manifest.json`, upload `start_frame_9x16.png` + `chunk_0n.wav`, paste `chunk_0n.prompt.txt`, check the face, save as `$P/inputs/grok/grok_avatar_0n.mp4`.
4. **Rebuild:** `python3 tools/avatar-explainer/make.py $P`
5. Watch and listen to `$P/reel.mp4` once before posting.

Changing the script, speed or voice moves the chunk boundaries: redo steps 3 and 4 if that happens.
