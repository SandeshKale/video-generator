import sys,glob
from PIL import Image
d=sys.argv[1]; fs=sorted(glob.glob(d+'/t*.png')); W=270;H=480;c=8;r=(len(fs)+c-1)//c
S=Image.new('RGB',(W*c,H*r))
for i,f in enumerate(fs): S.paste(Image.open(f).convert('RGB').resize((W,H)),((i%c)*W,(i//c)*H))
S.save(d+'/sheet.jpg',quality=85)
