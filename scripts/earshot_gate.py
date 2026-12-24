#!/usr/bin/env python3
"""Earshot voice / mix gate: runs `earshot critique` and turns its text report into one machine-readable verdict.

Why this exists (CLAUDE.md: "earshot is trusted for voice QC"): the raw command needs a PYTHONPATH incantation in this
container, takes 75-100 s, prints a long text report and can silently fall back to measuring only. This wrapper
  * extracts the audio track when you pass a video (ffmpeg),
  * runs `earshot critique <wav> [--video mp4]` with the right environment,
  * parses VERDICT, critical / major / minor counts, the scorecard rows and the FIX FIRST list,
  * says plainly when the listening models could NOT run (status UNAVAILABLE), and never reports a pass then.

usage
  python3 scripts/earshot_gate.py AUDIO_OR_VIDEO [--video reel.mp4] [--stem] [--out report.json] [--timeout 600]
  python3 scripts/earshot_gate.py --parse saved-critique.txt        # parse an existing report, run nothing
  --stem  the input is a single stem (e.g. voice only): "no music" / "mono" findings are expected and not counted.

status / exit code
  PASS         0  launch-grade, 0 critical, 0 major
  CLOSE        2  "close" or launch-grade but with a major issue: fix the named items, re-run
  FAIL         1  "needs work" / any critical issue
  UNAVAILABLE  3  earshot, torch/transformers/librosa or the models are missing, or the run timed out: NOT a pass
  (usage errors also exit 3)

JSON: {"schema": "earshot_gate/1", "status", "verdict", "counts": {"critical","major","minor"}, "metrics_in_range": [a, b],
       "scorecard": [{"group","name","value","range","status"}], "fix_first": [{"severity","text"}],
       "ran": {"critique": bool, "video": bool}, "input": "...", "notes": [...]}
"""
import argparse, json, os, re, shutil, subprocess, sys, tempfile

EXIT = dict(PASS=0, FAIL=1, CLOSE=2, UNAVAILABLE=3)
DEFAULT_PYPATH = ['/usr/local/lib/python3.13/site-packages']

VERDICT_RE = re.compile(r'^VERDICT:\s*(?P<v>[a-z\- ]+?)\s*-\s*(?P<a>\d+) of (?P<b>\d+) scored metrics in range.*?(?P<c>\d+) critical and (?P<m>\d+) major', re.M)
FIX_RE = re.compile(r'^\s*\d+\.\s*\[(critical|major|minor)\]\s*(.+)$', re.M)
ROW_RE = re.compile(r'^\s{2}(\w+)\s+(.+?)\s{2,}(\S.*?)\s{2,}(\S.*?)\s{2,}(\S.*?)\s{2,}(ok|low|high|\w[\w ]*\((?:minor|major|critical)\))\s*$', re.M)
UNAVAILABLE_MARKERS = ('No module named', 'ModuleNotFoundError', 'ImportError', 'command not found', 'could not load', 'Connection', 'OSError', 'CUDA')


def parse_critique(text, stem=False):
    """Parse an `earshot critique` text report. Never raises: an unparseable report yields status UNAVAILABLE."""
    notes = []
    m = VERDICT_RE.search(text)
    if not m:
        why = next((l.strip() for l in text.splitlines() if any(k in l for k in UNAVAILABLE_MARKERS)), 'no VERDICT line in the output')
        m2 = re.search(r"No module named '?(\w+)'?", why)
        if m2:
            why += ' -> install it (`pip install %s --target DIR`) and pass --pythonpath DIR or set EARSHOT_PYTHONPATH' % ('pyyaml' if m2.group(1) == 'yaml' else m2.group(1))
        return dict(schema='earshot_gate/1', status='UNAVAILABLE', verdict=None, counts=None, metrics_in_range=None, scorecard=[], fix_first=[],
                    ran=dict(critique=False, video='sync' in text), notes=['earshot produced no verdict: %s' % why[:240]])
    verdict = m.group('v').strip()
    fixes = [dict(severity=s, text=t.strip()) for s, t in FIX_RE.findall(text)]
    counts = dict(critical=int(m.group('c')), major=int(m.group('m')), minor=sum(1 for f in fixes if f['severity'] == 'minor'))
    if stem:                 # a stem has no music and is often mono: those findings are expected for a stem, not defects
        keep = []
        for f in fixes:
            if f['severity'] in ('critical', 'major') and re.search(r'\bmusic\b|\bmono\b|stereo', f['text'], re.I):
                notes.append('ignored for a stem: [%s] %s' % (f['severity'], f['text'][:90])); counts[f['severity']] -= 1
            else:
                keep.append(f)
        fixes = keep
        counts['minor'] = sum(1 for f in fixes if f['severity'] == 'minor')
    rows = []
    for g, name, val, rng, ref, st in ROW_RE.findall(text):
        rows.append(dict(group=g, name=name.strip(), value=val.strip(), range=rng.strip(), status=st.strip()))
    v = verdict.lower()
    if stem:                 # the headline verdict counted the findings we just discounted: decide from what is left
        status = 'FAIL' if counts['critical'] > 0 else ('CLOSE' if counts['major'] > 0 else 'PASS')
    elif counts['critical'] > 0 or v.startswith('needs work') or v.startswith('not ready'):
        status = 'FAIL'
    elif v.startswith('launch-grade') and counts['major'] == 0:
        status = 'PASS'
    else:
        status = 'CLOSE'
    return dict(schema='earshot_gate/1', status=status, verdict=verdict, counts=counts, metrics_in_range=[int(m.group('a')), int(m.group('b'))],
                scorecard=rows, fix_first=fixes, ran=dict(critique=True, video=bool(re.search(r'^\s+sync\s', text, re.M))), notes=notes)


def run_critique(wav, video, timeout, extra_pythonpath=None):
    env = dict(os.environ)
    extra = [p for p in (extra_pythonpath or env.get('EARSHOT_PYTHONPATH', '')).split(':') if p]
    pp = [p for p in env.get('PYTHONPATH', '').split(':') if p] + extra + [p for p in DEFAULT_PYPATH if os.path.isdir(p)]
    env['PYTHONPATH'] = ':'.join(dict.fromkeys(pp))
    cmd = ['earshot', 'critique', wav] + (['--video', video] if video else [])
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, env=env, timeout=timeout)
    except subprocess.TimeoutExpired:
        return None, 'earshot critique timed out after %d s' % timeout
    return (r.stdout + '\n' + r.stderr), None


def main():
    ap = argparse.ArgumentParser(prog='earshot_gate.py', description=__doc__.split('\n\n')[0], epilog=__doc__.split('\n\n', 1)[1], formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('input', nargs='?', help='a .wav/.mp3 audio file, or a video (its audio track is extracted)')
    ap.add_argument('--video', help='video to cross-check sync against (visual events vs sound onsets)')
    ap.add_argument('--stem', action='store_true', help='input is a single stem: ignore "no music" and "mono" findings')
    ap.add_argument('--out', help='write the JSON report here')
    ap.add_argument('--timeout', type=int, default=600)
    ap.add_argument('--pythonpath', help='extra PYTHONPATH for earshot (or set EARSHOT_PYTHONPATH), e.g. a folder holding a pip --target install of pyyaml')
    ap.add_argument('--parse', help='parse a saved `earshot critique` text file instead of running it')
    a = ap.parse_args()
    if a.parse:
        try:
            text = open(a.parse, encoding='utf8', errors='replace').read()
        except OSError as e:
            print('earshot_gate: cannot read %s: %s' % (a.parse, e), file=sys.stderr); sys.exit(3)
        rep = parse_critique(text, a.stem); rep['input'] = a.parse
    else:
        if not a.input:
            ap.print_help(sys.stderr); sys.exit(3)
        if not os.path.isfile(a.input):
            print('earshot_gate: input not found: %s' % a.input, file=sys.stderr); sys.exit(3)
        if not shutil.which('earshot'):
            rep = dict(schema='earshot_gate/1', status='UNAVAILABLE', verdict=None, counts=None, metrics_in_range=None, scorecard=[], fix_first=[],
                       ran=dict(critique=False, video=False), input=a.input, notes=['`earshot` is not on PATH: nothing was measured. Do NOT report a voice/mix result.'])
        else:
            wav, tmp = a.input, None
            if os.path.splitext(a.input)[1].lower() not in ('.wav', '.mp3', '.flac', '.ogg', '.m4a'):
                if not shutil.which('ffmpeg'):
                    print('earshot_gate: ffmpeg is needed to extract audio from %s' % a.input, file=sys.stderr); sys.exit(3)
                tmp = tempfile.mkdtemp(prefix='earshot_gate_'); wav = os.path.join(tmp, 'audio.wav')
                subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', a.input, '-vn', '-ac', '2', '-ar', '48000', wav], check=False, stdin=subprocess.DEVNULL)
                if not os.path.exists(wav):
                    print('earshot_gate: no audio track in %s' % a.input, file=sys.stderr); sys.exit(3)
                a.video = a.video or a.input
            text, err = run_critique(wav, a.video, a.timeout, a.pythonpath)
            rep = parse_critique(text, a.stem) if text is not None else dict(schema='earshot_gate/1', status='UNAVAILABLE', verdict=None, counts=None, metrics_in_range=None,
                                                                              scorecard=[], fix_first=[], ran=dict(critique=False, video=False), notes=[err])
            rep['input'] = a.input
            if tmp:
                shutil.rmtree(tmp, ignore_errors=True)
    if a.out:
        json.dump(rep, open(a.out, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    c = rep['counts'] or {}
    print('%-11s %s | critical %s major %s minor %s | in range %s' % (rep['status'], rep.get('verdict') or '-', c.get('critical', '-'), c.get('major', '-'), c.get('minor', '-'),
                                                                     '/'.join(map(str, rep['metrics_in_range'])) if rep['metrics_in_range'] else '-'))
    for f in rep['fix_first'][:5]:
        print('  [%s] %s' % (f['severity'], f['text'][:150]))
    for n in rep['notes']:
        print('  note: ' + n[:200])
    sys.exit(EXIT[rep['status']])


if __name__ == '__main__':
    main()
