import sys
from PIL import Image, ImageDraw
src, out = sys.argv[1], sys.argv[2]
step = int(sys.argv[3]) if len(sys.argv) > 3 else 200
im = Image.open(src).convert('RGB')
W, H = im.size
sc = 1000.0 / W
im2 = im.resize((int(W*sc), int(H*sc)))
d = ImageDraw.Draw(im2)
for x in range(0, W, step):
    d.line([(x*sc, 0), (x*sc, H*sc)], fill=(0, 255, 0), width=1)
    d.text((x*sc+2, 2), str(x), fill=(0, 255, 0))
for y in range(0, H, step):
    d.line([(0, y*sc), (W*sc, y*sc)], fill=(0, 255, 0), width=1)
    d.text((2, y*sc+2), str(y), fill=(0, 255, 0))
im2.save(out)
print(out, im.size)
