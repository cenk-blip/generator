import sys, json
from PIL import Image, ImageDraw
spec=json.load(open(sys.argv[1],encoding='utf-8'))
out=sys.argv[2]
cells=[]
for e in spec:
    im=Image.open(e['file']).convert('RGB')
    x,y,w,h=e['box']
    c=im.crop((x,y,x+w,y+h))
    s=min(3.0, 260/max(w,h)) if max(w,h)<260 else 260/max(w,h)
    c=c.resize((max(1,int(w*s)),max(1,int(h*s))), Image.NEAREST)
    cells.append((e['name'],c))
cols=4
cw=270; ch=300
rows=(len(cells)+cols-1)//cols
sheet=Image.new('RGB',(cols*cw, rows*ch),(20,20,20))
d=ImageDraw.Draw(sheet)
for i,(n,c) in enumerate(cells):
    r,co=divmod(i,cols)
    sheet.paste(c,(co*cw+5, r*ch+22))
    d.text((co*cw+5, r*ch+6), n, fill=(255,255,0))
sheet.save(out); print(out, sheet.size)
