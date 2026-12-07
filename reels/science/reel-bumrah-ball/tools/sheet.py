import sys, glob
from PIL import Image, ImageDraw
fs = sorted(glob.glob(sys.argv[1] + '/*.png')); w = int(sys.argv[3]) if len(sys.argv) > 3 else 360; h = w * 16 // 9; cols = min(len(fs), int(sys.argv[4]) if len(sys.argv) > 4 else 4); rows = (len(fs) + cols - 1) // cols
S = Image.new('RGB', (cols * w, rows * (h + 24)), 'white'); d = ImageDraw.Draw(S)
for i, f in enumerate(fs):
    im = Image.open(f).convert('RGB').resize((w, h)); x, y = i % cols * w, i // cols * (h + 24); S.paste(im, (x, y + 24)); d.text((x + 6, y + 6), f.split('/')[-1], fill='black')
S.save(sys.argv[2]); print(sys.argv[2], S.size)
