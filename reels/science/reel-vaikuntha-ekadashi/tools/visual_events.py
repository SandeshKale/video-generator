#!/usr/bin/env python3
"""Measure the picture events (cuts / big visual changes) of a rendered page with earshot's own detector and write audio/visual_events.json,
so tools/mix.py can put a sound attack exactly on each one.  usage: python3 tools/visual_events.py page.mp4   (needs earshot + its listen extra)
The page picture does not change when the mix changes, so run this once per page render."""
import sys, os, json, subprocess, tempfile
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = sys.argv[1]
with tempfile.TemporaryDirectory() as d:
    wav = d + '/a.wav'; out = d + '/e.json'
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', src, '-vn', '-ac', '2', '-ar', '48000', wav], check=True)
    subprocess.run(['earshot', 'critique', wav, '--video', src, '--json', '--out', out], check=True, stdout=subprocess.DEVNULL)
    ev = json.load(open(out))['events']['visual']
t = [round(float(x['t'] if isinstance(x, dict) else x), 3) for x in ev]
json.dump(t, open(R + '/audio/visual_events.json', 'w'))
print('visual events', t)
