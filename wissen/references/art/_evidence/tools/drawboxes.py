import sys, json
from PIL import Image, ImageDraw
spec = json.load(open(sys.argv[1], encoding='utf-8'))
out = sys.argv[2]
by = {}
for e in spec:
    by.setdefault(e['file'], []).append(e)
ims = []
for f, es in by.items():
    im = Image.open(f).convert('RGB')
    d = ImageDraw.Draw(im)
    for e in es:
        x,y,w,h = e['box']
        d.rectangle([x,y,x+w,y+h], outline=(0,255,0), width=4)
        d.text((x+4,y+4), e['name'][-12:], fill=(0,255,0))
    im.thumbnail((1400,1400))
    ims.append(im)
W = max(i.width for i in ims); H = sum(i.height for i in ims)
c = Image.new('RGB',(W,H),(0,0,0)); yy=0
for i in ims:
    c.paste(i,(0,yy)); yy+=i.height
c.save(out); print(out, c.size)
