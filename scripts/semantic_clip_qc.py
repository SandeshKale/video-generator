#!/usr/bin/env python3
"""Semantic clip verifier: the MANDATORY pre-assembly gate for every AI-generated / sourced video clip (see CLAUDE.md).

For each clip it
  1. runs objective checks (clean decode, resolution, black bars, frozen stretches, hard jumps inside the clip),
  2. extracts a frame strip: START / MID / END plus the FASTEST-MOTION SECOND (found by frame difference), saves the frames
     at native size and builds a labelled contact sheet,
  3. writes a vision-review prompt (checklist) for the things a script cannot see: warped faces/hands, floating feet,
     missing contact shadows, physics (gravity / momentum), likeness / logo / text errors, ultrarealism, temporal morphing,
  4. emits a machine-readable verdict per clip: PASS, RE-ROLL or PENDING_REVIEW.

This script cannot look at pictures itself. A clip only reaches PASS when a reviewer (Claude with image viewing, or a person)
has answered every checklist item for THAT file (bound by sha256) and no objective check failed. Without a completed
review the verdict is PENDING_REVIEW, which is NOT a pass and keeps the clip out of assembly.

usage
  python3 scripts/semantic_clip_qc.py CLIP_OR_DIR [CLIP_OR_DIR ...] [--out DIR] [--review review.json] [--recursive]
                                      [--cell 360] [--allow-static] [--json] [--prompt-only]
  1) prepare:  python3 scripts/semantic_clip_qc.py clips/            -> frames, contact sheets, review-prompt.md, review-template.json
  2) review:   open each <out>/<clip>/contact-sheet.png (and the full-size frames next to it), answer the checklist in a copy of
               review-template.json (ok true/false, a note when false; "na": true when an item does not apply)
  3) verdict:  python3 scripts/semantic_clip_qc.py clips/ --review review.json   -> semantic_qc.json with PASS / RE-ROLL
  After a RE-ROLL, replace the clip and run again: a changed file has a new sha256, so an old review no longer applies.

exit code  0 every clip PASS | 1 at least one RE-ROLL | 2 no RE-ROLL but at least one PENDING_REVIEW | 3 usage / missing tool

JSON schema "semantic_clip_qc/1" (written to <out>/semantic_qc.json, also printed with --json)
  {
    "schema": "semantic_clip_qc/1", "generated_utc": "...", "out_dir": "...",
    "summary": {"clips": n, "PASS": n, "RE-ROLL": n, "PENDING_REVIEW": n},
    "results": [{
      "clip": "name.mp4", "path": "...", "sha256": "...",
      "duration_s": 6.04, "fps": 24.0, "width": 480, "height": 854, "has_audio": true,
      "frames": {"start": "path", "mid": "path", "end": "path",
                 "fast": ["path","path","path"], "fast_window_s": [t0, t1]},
      "contact_sheet": "path", "review_prompt": "path",
      "motion": {"sample_fps": 12, "mean_diff": 4.1, "fastest_second": {"start_s": 1.2, "end_s": 2.2, "mean_diff": 9.8},
                 "longest_static_s": 0.0, "hard_jumps": []},
      "checks": [{"id": "decode", "level": "fail|warn|info|pass", "ok": true, "detail": "..."}],
      "vision_review": {"status": "missing|incomplete|stale|complete", "reviewer": "...", "items": {"<id>": {"ok": true, "na": false, "note": ""}}},
      "verdict": "PASS | RE-ROLL | PENDING_REVIEW",
      "reasons": ["human-readable reason", "..."]
    }]
  }
review file (--review): {"<clip name | stem | path>": {"reviewer": "who", "sha256": "optional, must match if given",
                         "items": {"<checklist id>": {"ok": true|false, "na": false, "note": "required when ok is false"}}}}
checklist ids: warped_face_hands, floating_feet, contact_shadows, physics, likeness_logo_text, ultrarealism, temporal_morphing
"""
import argparse, hashlib, json, os, shutil, subprocess, sys, datetime

EXIT_USAGE = 3
VIDEO_EXT = {'.mp4', '.mov', '.m4v', '.webm', '.mkv', '.avi'}

CHECKLIST = [
    ('warped_face_hands', 'Warped face / hands',
     'Faces: eyes, teeth, ears, glasses, hairline symmetric and stable; no melting or doubled features. Hands: five fingers, natural joints, '
     'nothing fused to objects. Look at the fastest-second frames, where artefacts are worst.',
     'a face or hand is distorted in ANY of the six frames, or fingers/limbs are wrong in number or fuse with props'),
    ('floating_feet', 'Floating feet / grounding',
     'Every person, animal, vehicle and prop touches what it should: feet on the floor, wheels on the road, cups on the table. No sliding or hovering.',
     'anything hovers, sinks into the ground, slides while its feet are planted, or is not supported by anything'),
    ('contact_shadows', 'Contact shadows and light direction',
     'Objects cast a shadow or occlusion where they touch a surface, and shadows/highlights agree with one light direction across the frame '
     '(the light in the first and last frame must agree with the mid frame).',
     'missing contact shadow, shadow pointing against the light, or a lit object with no matching light source'),
    ('physics', 'Physics: gravity, momentum, optics',
     'Falling things accelerate down, liquids pour and splash plausibly, cloth and hair follow motion, collisions transfer momentum, '
     'reflections / refraction / smoke behave. Compare the fastest-second frames in order.',
     'anything falls up, stops dead without cause, passes through a solid, changes size, or a mirror/lens/shadow disagrees with the scene'),
    ('likeness_logo_text', 'Likeness, logo and text errors',
     'Any real person recognisable (not allowed unless labelled and cleared)? Any logo, trademark, brand badge, watermark (e.g. generator mark), '
     'legible sign, label, number or gibberish lettering? Currency, number plates, screens, book pages?',
     'a legible or half-legible word / digit / logo / watermark, an unlabelled real-person likeness, or gibberish text that reads as text'),
    ('ultrarealism', 'Ultrarealism',
     'Would this pass as filmed footage at phone size AND at 1:1? Skin pores and fabric weave present, materials not waxy or plastic, '
     'lens behaviour believable (focus, grain, motion blur), no cartoon / CG-render look unless that is the brief.',
     'waxy / airbrushed skin, plastic materials, CG or illustration look, over-smooth textures, or an obviously synthetic scene'),
    ('temporal_morphing', 'Temporal consistency / morphing',
     'Compare START vs MID vs END: same people, same clothes, same number of objects, same layout. Nothing appears, vanishes, changes colour '
     'or shape between frames without a cause. (Hard cuts inside a clip count as a failure.)',
     'identity, clothing, object count, colour or geometry changes between start / mid / end, or the clip contains a cut'),
]
ITEM_IDS = [c[0] for c in CHECKLIST]


def die(msg, code=EXIT_USAGE):
    print('semantic_clip_qc: ' + msg, file=sys.stderr); sys.exit(code)


def need_tools():
    missing = [t for t in ('ffmpeg', 'ffprobe') if not shutil.which(t)]
    if missing:
        die('required tool(s) not found on PATH: %s. Install ffmpeg (e.g. `apt-get install ffmpeg`) and retry.' % ', '.join(missing))
    try:
        import numpy, PIL  # noqa: F401
    except ImportError as e:
        die('missing Python package (%s). Install with `pip install numpy pillow`.' % e.name)


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def probe(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-print_format', 'json', '-show_streams', '-show_format', path], capture_output=True, text=True)
    if r.returncode != 0:
        return None, r.stderr.strip()
    j = json.loads(r.stdout)
    v = next((s for s in j.get('streams', []) if s.get('codec_type') == 'video' and s.get('disposition', {}).get('attached_pic', 0) == 0), None)
    if not v:
        return None, 'no video stream'
    a = any(s.get('codec_type') == 'audio' for s in j.get('streams', []))
    num, den = (v.get('avg_frame_rate') or v.get('r_frame_rate') or '0/1').split('/')
    fps = float(num) / float(den) if float(den) else 0.0
    dur = float(v.get('duration') or j['format'].get('duration') or 0)
    return dict(width=int(v['width']), height=int(v['height']), fps=round(fps, 3), duration=round(dur, 3), codec=v.get('codec_name'), has_audio=a), None


def decode_check(path):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-xerror', '-i', path, '-map', '0:v:0', '-f', 'null', '-'], capture_output=True, text=True)
    return r.returncode == 0 and not r.stderr.strip(), r.stderr.strip()[:300]


def gray_samples(path, info, sample_fps=12, W=160):
    import numpy as np
    H = max(2, int(round(info['height'] * W / info['width'] / 2.0)) * 2)
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-map', '0:v:0', '-vf', 'fps=%d,scale=%d:%d,format=gray' % (sample_fps, W, H), '-f', 'rawvideo', '-'], capture_output=True)
    if r.returncode != 0 or not r.stdout:
        return None, W, H
    F = np.frombuffer(r.stdout, np.uint8)
    n = len(F) // (W * H)
    return F[:n * W * H].reshape(n, H, W), W, H


def analyse_motion(F, sample_fps, allow_static):
    import numpy as np
    n = len(F)
    if n < 3:
        return None, [dict(id='motion', level='fail', ok=False, detail='fewer than 3 sampled frames: clip too short to judge')]
    d = np.abs(F[1:].astype(np.float32) - F[:-1].astype(np.float32)).mean(axis=(1, 2))      # d[i] = change from sample i to i+1
    win = min(sample_fps, len(d))
    cs = np.concatenate([[0], np.cumsum(d)])
    sums = cs[win:] - cs[:-win] if len(d) > win else np.array([d.sum()])
    k = int(np.argmax(sums)); t0 = k / sample_fps; t1 = min(n / sample_fps, t0 + 1.0)
    # static stretches: consecutive diffs below a small threshold
    static_thr = 0.35; longest = run = 0
    for v in d:
        run = run + 1 if v < static_thr else 0; longest = max(longest, run)
    longest_s = round(longest / sample_fps, 2)
    med = float(np.median(d)); jumps = [dict(t_s=round((i + 1) / sample_fps, 2), diff=round(float(v), 1)) for i, v in enumerate(d) if v > 35 and v > 6 * max(med, 1.0)]
    motion = dict(sample_fps=sample_fps, mean_diff=round(float(d.mean()), 2), median_diff=round(med, 2),
                  fastest_second=dict(start_s=round(t0, 2), end_s=round(t1, 2), mean_diff=round(float(sums[k] / win), 2)),
                  longest_static_s=longest_s, hard_jumps=jumps)
    checks = []
    if longest_s > 1.5 and not allow_static:
        checks.append(dict(id='motion', level='fail', ok=False, detail='frozen / near-static stretch of %.2f s (limit 1.5 s; pass --allow-static for a deliberate hold)' % longest_s))
    else:
        checks.append(dict(id='motion', level='pass', ok=True, detail='mean frame difference %.2f/255, longest static stretch %.2f s' % (motion['mean_diff'], longest_s)))
    if jumps:
        checks.append(dict(id='hard_jump', level='warn', ok=False, detail='abrupt frame jump(s) at %s s: possible cut or morph inside the clip, inspect START/MID/END' % ', '.join(str(j['t_s']) for j in jumps[:4])))
    if d[:sample_fps // 2].mean() < static_thr and d[-sample_fps // 2:].mean() < static_thr:
        checks.append(dict(id='frozen_ends', level='warn', ok=False, detail='first and last half-second are both still: the clip may be a freeze at both ends'))
    return motion, checks


def border_check(F):
    import numpy as np
    m = F.mean(axis=0); s = F.std(axis=0); H, W = m.shape; b = max(2, int(0.03 * min(H, W)))
    sides = dict(top=(m[:b], s[:b]), bottom=(m[-b:], s[-b:]), left=(m[:, :b], s[:, :b]), right=(m[:, -b:], s[:, -b:]))
    bars = [k for k, (mm, ss) in sides.items() if mm.mean() < 10 and ss.mean() < 3]
    return bars


def run_ff_frame(path, t, out, duration=None):
    """Extract one frame. Seeking at or past the last frame makes ffmpeg write NOTHING (exit 0), which used to crash short
    window clips: clamp into the clip, and fall back to the very last frame (-sseof) if the file is still missing."""
    if duration:
        t = min(t, max(0.0, duration - 0.05))
    if os.path.exists(out):
        os.remove(out)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '%.3f' % max(0, t), '-i', path, '-map', '0:v:0', '-frames:v', '1', out], check=False)
    if not os.path.exists(out) or os.path.getsize(out) == 0:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-sseof', '-0.2', '-i', path, '-map', '0:v:0', '-update', '1', '-frames:v', '1', out], check=False)
    if not os.path.exists(out) or os.path.getsize(out) == 0:
        raise RuntimeError('could not extract a frame at %.2fs from %s' % (t, path))


def make_sheet(clip_name, info, frames, labels, out, cell_w):
    from PIL import Image, ImageDraw, ImageFont
    def font(sz):
        for p in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf', 'DejaVuSans-Bold.ttf'):
            try: return ImageFont.truetype(p, sz)
            except Exception: pass
        try: return ImageFont.load_default(sz)
        except TypeError: return ImageFont.load_default()
    ims = [Image.open(p).convert('RGB') for p in frames]
    cell_h = int(round(ims[0].height * cell_w / ims[0].width)); pad = 10; lab = 30; head = 46
    cols = 3; rows = 2
    sheet = Image.new('RGB', (cols * cell_w + (cols + 1) * pad, head + rows * (cell_h + lab) + (rows + 1) * pad), (24, 26, 32))
    dr = ImageDraw.Draw(sheet)
    dr.text((pad, 10), '%s   %dx%d  %.2f fps  %.2f s' % (clip_name, info['width'], info['height'], info['fps'], info['duration']), fill=(240, 240, 240), font=font(22))
    for i, (im, lb) in enumerate(zip(ims, labels)):
        r, c = divmod(i, cols); x = pad + c * (cell_w + pad); y = head + pad + r * (cell_h + lab + pad)
        dr.rectangle([x, y, x + cell_w, y + lab], fill=(250, 200, 40) if r == 0 else (90, 190, 255)); dr.text((x + 8, y + 4), lb, fill=(10, 10, 10), font=font(18))
        sheet.paste(im.resize((cell_w, cell_h)), (x, y + lab))
    sheet.save(out)


def prompt_text(clip, res, sheet_rel, frames):
    lines = ['# Vision review: %s' % clip, '',
             'Open the contact sheet `%s` and the full-size frames next to it (`start`, `mid`, `end`, `fast_1..3`). Top row = START / MID / END; '
             'bottom row = three frames from the FASTEST-MOTION second (%.2f-%.2f s), where AI artefacts are worst. Look at 1:1 for faces, hands and any text.'
             % (sheet_rel, res['motion']['fastest_second']['start_s'], res['motion']['fastest_second']['end_s']), '',
             'For EACH item answer ok=true (clean) or ok=false (RE-ROLL) with a one-line note naming the timestamp and the defect; "na": true when the item cannot apply (e.g. no people in shot).', '']
    for i, (cid, title, q, bad) in enumerate(CHECKLIST, 1):
        lines += ['%d. **%s** (`%s`)' % (i, title, cid), '   - Check: ' + q, '   - RE-ROLL if: ' + bad, '']
    lines += ['Record the answers in the review JSON:', '```json',
              json.dumps({clip: {'reviewer': '<name or model>', 'items': {cid: {'ok': True, 'na': False, 'note': ''} for cid in ITEM_IDS}}}, indent=1, ensure_ascii=False), '```',
              'Any ok=false item makes the clip RE-ROLL: regenerate or replace it, then run the verifier again (the new file needs a new review).']
    return '\n'.join(lines) + '\n'


def lookup_review(reviews, clip_path, clip_name):
    stem = os.path.splitext(clip_name)[0]
    for k in (clip_name, stem, clip_path, os.path.relpath(clip_path)):
        if k in reviews:
            return reviews[k]
    return None


def evaluate(res, review):
    reasons = []; fails = [c for c in res['checks'] if c['level'] == 'fail']
    for c in fails:
        reasons.append('check %s: %s' % (c['id'], c['detail']))
    status = 'missing'; items = {}; reviewer = None
    if review is not None:
        reviewer = review.get('reviewer'); items = review.get('items', {}) or {}
        if review.get('sha256') and review['sha256'] != res['sha256']:
            status = 'stale'; reasons.append('review is for a different file (sha256 mismatch): the clip changed after review, review it again')
            items = {}
        else:
            answered = [i for i in ITEM_IDS if i in items and isinstance(items[i], dict) and isinstance(items[i].get('ok'), bool)]
            status = 'complete' if len(answered) == len(ITEM_IDS) else 'incomplete'
    bad = []
    for cid in ITEM_IDS:
        it = items.get(cid)
        if isinstance(it, dict) and it.get('ok') is False:
            note = (it.get('note') or '').strip() or '(no note given)'
            title = next(c[1] for c in CHECKLIST if c[0] == cid)
            bad.append('%s: %s' % (title, note))
    reasons += ['review item %s' % b for b in bad]
    pending = []
    if status in ('missing', 'stale'):
        pending.append('vision review not recorded for this file')
    elif status == 'incomplete':
        pending.append('vision review incomplete, unanswered: ' + ', '.join(i for i in ITEM_IDS if not (i in items and isinstance(items[i], dict) and isinstance(items[i].get('ok'), bool))))
    res['vision_review'] = dict(status=status, reviewer=reviewer, items=items)
    if fails or bad:
        res['verdict'] = 'RE-ROLL'
    elif pending:
        res['verdict'] = 'PENDING_REVIEW'; reasons += pending
    else:
        res['verdict'] = 'PASS'; reasons.append('all objective checks passed and all %d review items answered ok' % len(ITEM_IDS))
    res['reasons'] = reasons
    return res


def parse_windows(items):
    out = {}
    for it in items:
        try:
            k, v = it.rsplit('=', 1); a, b = v.split('-'); a, b = float(a), float(b)
        except ValueError:
            die('bad --window %r (want CLIP=START-END, seconds)' % it)
        if not (0 <= a < b):
            die('bad --window %r: need 0 <= START < END' % it)
        out[k] = (a, b)
    return out


def process(path, out_root, args, reviews):
    name = os.path.basename(path); stem = os.path.splitext(name)[0]
    res = dict(clip=name, path=path, sha256=sha256_file(path))
    info, err = probe(path)
    od = os.path.join(out_root, args._dirs.get(os.path.abspath(path), stem)); os.makedirs(od, exist_ok=True)
    if not info:
        res.update(checks=[dict(id='probe', level='fail', ok=False, detail='ffprobe could not read a video stream: %s' % err)], frames={}, contact_sheet=None, review_prompt=None, motion=None)
        return evaluate(res, lookup_review(reviews, path, name))
    res.update(duration_s=info['duration'], fps=info['fps'], width=info['width'], height=info['height'], codec=info['codec'], has_audio=info['has_audio'])
    checks = []
    ok, dmsg = decode_check(path)
    checks.append(dict(id='decode', level='pass' if ok else 'fail', ok=ok, detail='decodes clean' if ok else 'decode errors: ' + dmsg))
    checks.append(dict(id='resolution', level='info', ok=True, detail='%dx%d, %.2f fps, %.2f s, %s%s' % (info['width'], info['height'], info['fps'], info['duration'], info['codec'], ', audio track present (drop it at assembly)' if info['has_audio'] else '')))
    if info['duration'] < 0.5:
        checks.append(dict(id='duration', level='fail', ok=False, detail='clip shorter than 0.5 s'))
    F, W, H = gray_samples(path, info, 12)
    win = args._windows.get(name) or args._windows.get(stem) or args._windows.get(path)
    t_off = 0.0; dur_eff = info['duration']
    if win and F is not None:
        a, b = win; b = min(b, info['duration']); a = min(a, max(0.0, b - 0.3))
        F = F[int(a * 12):max(int(a * 12) + 3, int(b * 12))]; t_off = a; dur_eff = b - a; res['used_window_s'] = [round(a, 3), round(b, 3)]
        checks.append(dict(id='window', level='info', ok=True, detail='judged on the used window %.2f-%.2f s only' % (a, b)))
    motion = None; frames = {}; sheet = None; prompt_path = None
    if F is None:
        checks.append(dict(id='motion', level='fail', ok=False, detail='could not decode frames for motion analysis'))
    else:
        motion, mchecks = analyse_motion(F, 12, args.allow_static); checks += mchecks
        bars = border_check(F)
        if bars:
            checks.append(dict(id='black_bars', level='warn', ok=False, detail='uniform dark edge band(s): %s (letterbox / pillarbox or burned border), crop at assembly' % ', '.join(bars)))
        if motion:
            dur = dur_eff; f0, f1 = motion['fastest_second']['start_s'], motion['fastest_second']['end_s']
            ts = dict(start=min(0.08, dur / 4), mid=dur / 2, end=max(0, dur - 0.12), fast_1=f0 + 0.05, fast_2=(f0 + f1) / 2, fast_3=max(f0, f1 - 0.08))
            ts = {k: v + t_off for k, v in ts.items()}
            paths = {}
            for k, t in ts.items():
                p = os.path.join(od, k + '.png'); run_ff_frame(path, t, p, info['duration']); paths[k] = p
            frames = dict(start=paths['start'], mid=paths['mid'], end=paths['end'], fast=[paths['fast_1'], paths['fast_2'], paths['fast_3']], fast_window_s=[round(f0 + t_off, 2), round(f1 + t_off, 2)])
            if t_off:     # report times in the clip's own timeline, not relative to the window
                motion['fastest_second'].update(start_s=round(f0 + t_off, 2), end_s=round(f1 + t_off, 2))
                for j in motion['hard_jumps']:
                    j['t_s'] = round(j['t_s'] + t_off, 2)
            sheet = os.path.join(od, 'contact-sheet.png')
            labels = ['START %.2fs' % ts['start'], 'MID %.2fs' % ts['mid'], 'END %.2fs' % ts['end'],
                      'FAST %.2fs' % ts['fast_1'], 'FAST %.2fs' % ts['fast_2'], 'FAST %.2fs' % ts['fast_3']]
            make_sheet(name, info, [paths['start'], paths['mid'], paths['end'], paths['fast_1'], paths['fast_2'], paths['fast_3']], labels, sheet, args.cell)
    res.update(checks=checks, motion=motion, frames=frames, contact_sheet=sheet)
    if motion:
        prompt_path = os.path.join(od, 'review-prompt.md')
        open(prompt_path, 'w', encoding='utf8').write(prompt_text(name, res, os.path.relpath(sheet, od) if sheet else '', frames))
    res['review_prompt'] = prompt_path
    return evaluate(res, lookup_review(reviews, path, name))


def unique_dirs(clips):
    """Output folder per clip. Plain stem when unique; shot01.mp4 + shot01.webm, or 01.mp4 in two folders, used to share one folder
    and silently overwrite each other's frames and contact sheet, so a clash adds the extension and then a short path hash."""
    stems = {}
    for c in clips:
        stems.setdefault(os.path.splitext(os.path.basename(c))[0], []).append(c)
    out = {}
    for stem, group in stems.items():
        if len(group) == 1:
            out[os.path.abspath(group[0])] = stem; continue
        seen = {}
        for c in group:
            seen.setdefault(os.path.splitext(c)[1].lower().lstrip('.'), []).append(c)
        for ext, g in seen.items():
            for c in g:
                out[os.path.abspath(c)] = '%s-%s' % (stem, ext) if len(g) == 1 else '%s-%s-%s' % (stem, ext, hashlib.sha1(os.path.abspath(c).encode()).hexdigest()[:6])
    return out


def collect(inputs, recursive):
    clips = []
    for p in inputs:
        if os.path.isdir(p):
            walker = os.walk(p) if recursive else [(p, [], sorted(os.listdir(p)))]
            for root, dirs, files in walker:
                dirs[:] = sorted(d for d in dirs if d not in ('semantic-qc', 'frames'))
                for f in sorted(files):
                    if os.path.splitext(f)[1].lower() in VIDEO_EXT:
                        clips.append(os.path.join(root, f))
        elif os.path.isfile(p):
            clips.append(p)
        else:
            die('input not found: %s' % p)
    if not clips:
        die('no video clips found in: %s (extensions: %s)' % (' '.join(inputs), ' '.join(sorted(VIDEO_EXT))))
    return clips


def main():
    ap = argparse.ArgumentParser(prog='semantic_clip_qc.py', description=__doc__.split('\n\n')[0],
                                 epilog=__doc__.split('\n\n', 1)[1], formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('inputs', nargs='+', help='a clip file, or a directory of clips')
    ap.add_argument('--out', default='qa/semantic-qc', help='output directory (default qa/semantic-qc)')
    ap.add_argument('--review', help='review JSON with the vision-checklist answers (see schema below)')
    ap.add_argument('--recursive', action='store_true', help='descend into sub-directories')
    ap.add_argument('--cell', type=int, default=360, help='contact-sheet cell width in px (default 360)')
    ap.add_argument('--allow-static', action='store_true', help='do not fail a deliberate hold (static stretch over 1.5 s)')
    ap.add_argument('--json', action='store_true', help='print the full JSON report on stdout')
    ap.add_argument('--window', action='append', default=[], metavar='CLIP=START-END',
                    help='judge only the part of CLIP that the cut really uses, e.g. shot05.mp4=1.0-3.4 (seconds, repeatable). Motion checks and the '
                         'START/MID/END/fast frames are taken inside the window; the window is recorded in the report. A defect outside the window is not counted.')
    ap.add_argument('--prompt-only', action='store_true', help='print the review checklist and exit (no clip needed: pass any path)')
    if len(sys.argv) == 1:
        ap.print_help(sys.stderr); sys.exit(EXIT_USAGE)
    args = ap.parse_args()
    if args.prompt_only:
        print(prompt_text('<clip>', dict(motion=dict(fastest_second=dict(start_s=0, end_s=1))), 'contact-sheet.png', {})); return
    need_tools()
    args._windows = parse_windows(args.window)
    reviews = {}
    if args.review:
        try:
            reviews = json.load(open(args.review, encoding='utf8'))
        except (OSError, ValueError) as e:
            die('cannot read review file %s: %s' % (args.review, e))
        if not isinstance(reviews, dict):
            die('review file must be a JSON object keyed by clip name')
    clips = collect(args.inputs, args.recursive)
    os.makedirs(args.out, exist_ok=True)
    args._dirs = unique_dirs(clips)
    results = []
    for c in clips:
        try:
            results.append(process(c, args.out, args, reviews))
        except Exception as e:      # one unreadable / odd clip must never abort the whole batch: it is a RE-ROLL with the reason
            r = dict(clip=os.path.basename(c), path=c, sha256=sha256_file(c) if os.path.isfile(c) else '', checks=[dict(id='internal', level='fail', ok=False, detail='verifier error: %s: %s' % (type(e).__name__, e))],
                     frames={}, contact_sheet=None, review_prompt=None, motion=None)
            results.append(evaluate(r, None))
    summ = dict(clips=len(results)); [summ.__setitem__(v, sum(1 for r in results if r['verdict'] == v)) for v in ('PASS', 'RE-ROLL', 'PENDING_REVIEW')]
    report = dict(schema='semantic_clip_qc/1', generated_utc=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), out_dir=args.out, summary=summ, results=results)
    tmpl = {r['clip']: dict(reviewer='', sha256=r['sha256'], items={cid: dict(ok=None, na=False, note='') for cid in ITEM_IDS}) for r in results}
    json.dump(tmpl, open(os.path.join(args.out, 'review-template.json'), 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    jp = os.path.join(args.out, 'semantic_qc.json'); json.dump(report, open(jp, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    if args.json:
        print(json.dumps(report, indent=1, ensure_ascii=False))
    else:
        for r in results:
            print('%-16s %-15s %s' % (r['verdict'], r['clip'], '; '.join(r['reasons'])[:150]))
            if r.get('contact_sheet'):
                print('%-16s contact sheet: %s' % ('', r['contact_sheet']))
        print('summary: %s   report: %s' % (json.dumps(summ), jp))
    sys.exit(1 if summ['RE-ROLL'] else (2 if summ['PENDING_REVIEW'] else 0))


if __name__ == '__main__':
    main()
