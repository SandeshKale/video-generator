#!/usr/bin/env bash
# One-command turnkey (after clips are in clips/ and qa/semantic-qc.json is written). Template: claude/reel-samvidhan page + tools.
set -e; cd "$(dirname "$0")"
bash tools/check_clips.sh
python3 -c "import json;d=json.load(open('qa/semantic-qc.json'));bad=[k for k,v in d.items() if v['verdict']=='RE-ROLL'];assert not bad,('RE-ROLL clips block assembly: %s (see qa/reroll-prompts.md)'%bad)"
echo "1 voice: python3 voice/build_voice.py 1.0 ; coverage gate 0.93-1.08 ; earshot on audio"
echo "2 timing: python3 tools/make_timing.py ; 3 page: site/index.html from assembly.json ; 4 render: REEL_FPS=30 bun ../../../scripts/render.mjs site out/page.mp4 (two slices) ; 5 finish: loudnorm -14, mux ; 6 gates: overlay-lint, motion gate, text proof, reviewer"
