import sys, json
from PIL import Image, ImageDraw
# boxes.py <img> <out> <json list of [name,x,y,w,h]>
src, out = sys.argv[1], sys.argv[2]
bx = json.load(open(sys.argv[3], encoding='utf-8'))
im = Image.open(src).convert('RGB')
W, H = im.size
sc = 1200.0 / W
im2 = im.resize((int(W*sc), int(H*sc)))
d = ImageDraw.Draw(im2)
for b in bx:
    n, x, y, w, h = b[0], *map(int, b[1:5])
    d.rectangle([x*sc, y*sc, (x+w)*sc, (y+h)*sc], outline=(0, 255, 0), width=2)
    d.text((x*sc+2, y*sc-11), n, fill=(0, 255, 0))
im2.save(out)
print(out)
