import sys, os, subprocess
from PIL import Image, ImageDraw
vid, pre, t0, t1, step = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
cols = int(sys.argv[6]); out = sys.argv[7]
tw = int(sys.argv[8]) if len(sys.argv)>8 else 300
th = int(tw*1178/2114)
d = os.path.dirname(out)
ts=[]; t=t0
while t <= t1+1e-6:
    ts.append(round(t,2)); t+=step
paths=[]
for t in ts:
    p = os.path.join(d, f"_{pre}_{t:.2f}.jpg")
    if not os.path.exists(p):
        subprocess.run(["ffmpeg","-v","error","-ss",str(t),"-i",vid,"-frames:v","1","-vf",f"scale={tw}:{th}","-q:v","4","-y",p],check=False)
    if os.path.exists(p): paths.append((t,p))
rows = (len(paths)+cols-1)//cols
sheet = Image.new('RGB',(cols*tw, rows*(th+14)),(20,20,20))
dr = ImageDraw.Draw(sheet)
for i,(t,p) in enumerate(paths):
    try: im = Image.open(p).convert('RGB')
    except: continue
    r,c = divmod(i,cols)
    sheet.paste(im,(c*tw, r*(th+14)+14))
    dr.text((c*tw+3, r*(th+14)+2), f"{t:.1f}s", fill=(255,255,0))
sheet.save(out)
print(out, sheet.size, len(paths))
