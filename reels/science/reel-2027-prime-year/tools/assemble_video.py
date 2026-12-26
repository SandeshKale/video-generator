#!/usr/bin/env python3
"""/tmp/p27c/c*.webm -> site/scene.webm ; labels-*.json -> site/labels.js"""
import glob, json, os, subprocess
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
fs = sorted(glob.glob('/tmp/p27c/c??.webm')); open('/tmp/p27c/list.txt', 'w').write(''.join("file '%s'\n" % f for f in fs))
subprocess.check_call(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', '/tmp/p27c/list.txt', '-c', 'copy', R + '/site/scene.webm'])
L = {}
for f in sorted(glob.glob('/tmp/p27c/labels-*.json')):
    for k, v in json.load(open(f)).items(): L[int(k)] = {n: [a[0], a[1]] for n, a in v.items() if a[2] > 0}
open(R + '/site/labels.js', 'w').write('window.LABELS=' + json.dumps({k: L[k] for k in sorted(L)}, separators=(',', ':')) + ';')
print('chunks', len(fs), 'frames', len(L), os.path.getsize(R + '/site/scene.webm') // 1024, 'KB')
