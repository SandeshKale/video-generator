#!/usr/bin/env python3
"""Semantic QC of a built avatar explainer:  python3 qc.py <project>  -> qc.json (measured checks, not an opinion)"""
import sys, os, re, json, subprocess, glob, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import textnorm
P = os.path.abspath(sys.argv[1]); PY = '/root/vv/bin/python' if os.path.exists('/root/vv/bin/python') else sys.executable
J = lambda f: json.load(open(os.path.join(P, f)))
sc, fp, v, C = J('script.json'), J('factpack.json'), J('verify.json'), J('reel.config.json'); out = P + '/' + C['output']
checks = []
def chk(name, ok, detail=''): checks.append({'check': name, 'ok': bool(ok), 'detail': str(detail)})
chk('1080x1920, 30 fps, clean decode', v['resolution'] == '1080x1920' and v['fps'] == '30/1' and v['clean_decode'], f"{v['resolution']} {v['fps']}")
chk('length within 15% of target', abs(v['duration_s'] - sc['target_s']) <= .15 * sc['target_s'], f"{v['duration_s']} s vs {sc['target_s']} s")
chk('master -14 LUFS (+/-1)', abs(v['lufs'] - C['lufs']) <= 1, f"{v['lufs']} LUFS, peak {v['true_peak_db']} dB")
x = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', P + '/audio/narration.wav', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-']), 'float32')
on = next(i for i in range(0, len(x), 160) if np.sqrt(np.mean(x[i:i + 160] ** 2)) > .02) / 16000
chk('voice starts at 0.00 s (<=0.15)', on <= .15, f'{on:.2f} s')
chk('voice over music: worst word >= 13 dB', v['mix']['min'] >= 13, v['mix'])
ls_ = v.get('lip_sync')
if ls_ and ls_.get('per_clip'):
    chk('lip-sync retimed on every clip', all(c['anchors'] >= 3 for c in ls_['per_clip']), f"anchors {[c['anchors'] for c in ls_['per_clip']]}, picture speed {ls_['video_speed_min']}x-{ls_['video_speed_max']}x, clip pace {[c['pace'] for c in ls_['per_clip']]}")
st = [s[2] for s in v['shots']] + [v['duration_s']]; lens = [round(b - a, 2) for a, b in zip(st, st[1:])]
chk('a cut at least every 6 s', max(lens) <= 6, f'shot lengths {lens}')
facts = {f['id']: f for f in fp['facts']}
bad = []
for g in sc['groups']:
    shown = g['text'] + ' ' + json.dumps({k: w for k, w in (g.get('visual') or {}).items() if k not in ('type', 'id', 'size', 'from', 'to', 'photo', 'icon', 'icons', 'logo', 'logo2', 'mark')}, ensure_ascii=False)
    shown += ' ' + ' '.join(str(g['visual'][k]) for k in ('from', 'to') if k in g['visual'])
    allowed = {n.rstrip('%+°') for i in g['facts'] for n in facts[i]['numbers']}
    used = [n for n in re.findall(r'\d[\d,]*', shown.replace('nerdlogic.co', '')) if n.rstrip(',') not in allowed]
    if g['facts'] and used and g['visual']['type'] not in ('list',): bad.append((g['id'], used))
    if not g['facts'] and re.search(r'\d', g['text']): bad.append((g['id'], 'number without fact'))
chk('every number on screen comes from a cited fact', not bad, bad)
est = [g['id'] for g in sc['groups'] if any(facts[i]['estimate'] for i in g['facts']) and g['visual']['type'] in ('stat', 'calc') and not re.search('अनुमान|example|करीब', json.dumps(g, ensure_ascii=False))]
chk('estimates are labelled', not est, est)
code = ("import sys,json,subprocess,numpy as np\nfrom faster_whisper import WhisperModel\nm=WhisperModel('small',device='cpu',compute_type='int8')\nx=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar','16000','-f','f32le','-']),'float32').copy()\n"
        "out=[]\nfor c in (json.load(open(sys.argv[2])) if sys.argv[3] != 'whole' else [{'start': 0, 'end': len(x) / 16000}]):\n    s,_=m.transcribe(x[int(c['start']*16000):int(c['end']*16000)],language='hi',vad_filter=True,condition_on_previous_text=False)\n    out.append(' '.join(g.text for g in s))\nprint(' '.join(out))")
heard = subprocess.check_output([PY, '-c', code, out, P + '/inputs/grok_audio/manifest.json', 'whole' if v['avatar'] == 'clips, own voice' else 'chunks'], text=True, stderr=subprocess.DEVNULL).strip()
say = ' '.join(g.get('say', g['text']) for g in sc['groups']); cov = textnorm.coverage(say, heard)
chk('speech in the final mp4 matches the script (>=80% of consonant skeleton)', cov >= .8, f'{cov:.0%}')
demos = [g['visual']['id'] for g in sc['groups'] if g.get('visual', {}).get('type') == 'demo']
owed = [d for d in demos if not glob.glob(f'{P}/inputs/demo/{d}.*')]
lint = subprocess.run(['bun', HERE + '/../../scripts/overlay-lint.mjs', P + '/site', '0.25'], capture_output=True, text=True, timeout=600).stdout
m = re.search(r'overlay-lint: (\d+) unique', lint); chk('overlay lint: 0 findings', m and m.group(1) == '0', lint[-600:])
es = subprocess.run(['/root/vv/bin/earshot' if os.path.exists('/root/vv/bin/earshot') else 'earshot', 'critique', out], capture_output=True, text=True, timeout=900)
rep = {'reel': C['slug'], 'passed': sum(c['ok'] for c in checks), 'of': len(checks), 'checks': checks, 'heard': heard,
       'blockers': {'avatar_clips_owed': 0 if v['avatar'] in ('grok clips', 'clips, own voice') else v['grok_chunks'], 'demo_recordings_owed': owed, 'facts': fp['verification'], 'listened_by_a_person': False},
       'earshot_critique': (es.stdout or es.stderr)[-2500:]}
json.dump(rep, open(P + '/qc.json', 'w'), indent=1, ensure_ascii=False)
print(C['slug'], f"{rep['passed']}/{rep['of']}", [c['check'] + ': ' + c['detail'][:160] for c in checks if not c['ok']])
