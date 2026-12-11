#!/usr/bin/env python3
"""Motion gate on the delivered MP4: frames at 10 fps (270x480 gray), mean abs pixel diff between t and t+0.4 s; flags any t where the diff is below THR (static frame)."""
import subprocess, sys, numpy as np
mp4 = sys.argv[1]; THR = float(sys.argv[2]) if len(sys.argv) > 2 else 1.5
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', mp4, '-vf', 'fps=10,scale=270:480,format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, 480, 270).astype(np.float32); n = len(fr); print('frames@10fps', n)
d = np.array([np.abs(fr[i + 4] - fr[i]).mean() for i in range(n - 4)])
bad = [(round(i / 10, 1), round(float(d[i]), 2)) for i in range(len(d)) if d[i] < THR]
print('min diff %.2f at t=%.1f; median %.2f; below %.1f: %d windows' % (d.min(), d.argmin() / 10, np.median(d), THR, len(bad))); print(bad[:40])
sys.exit(1 if bad else 0)
