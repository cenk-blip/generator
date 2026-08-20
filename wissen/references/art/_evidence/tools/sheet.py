import sys, os, glob
from PIL import Image, ImageDraw

d = sys.argv[1]; out = sys.argv[2]
step = int(sys.argv[3]) if len(sys.argv)>3 else 1
a = int(sys.argv[4]) if len(sys.argv)>4 else 0
b = int(sys.argv[5]) if len(sys.argv)>5 else 10**9
cols = int(sys.argv[6]) if len(sys.argv)>6 else 8
files = sorted(glob.glob(os.path.join(d,'*.jpg')))
sel = [(i,f) for i,f in enumerate(files) if a<=i<=b and (i-a)%step==0]
im0 = Image.open(sel[0][1]); W,H = im0.size
tw, th = 240, int(240*H/W)
rows = (len(sel)+cols-1)//cols
sheet = Image.new('RGB',(cols*tw, rows*(th+16)),(20,20,20))
dr = ImageDraw.Draw(sheet)
for k,(i,f) in enumerate(sel):
    r,c = divmod(k,cols)
    sheet.paste(Image.open(f).resize((tw,th)), (c*tw, r*(th+16)))
    dr.text((c*tw+4, r*(th+16)+th+2), f"t={i}s", fill=(255,255,0))
sheet.save(out)
print(out, sheet.size, len(sel))
