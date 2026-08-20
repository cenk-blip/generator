import sys, numpy as np
from PIL import Image

def hexof(c): return '#%02X%02X%02X' % tuple(int(round(float(v))) for v in c[:3])
def ylevel(c):
    r,g,b = [float(v) for v in c[:3]]
    return 16 + (65.481*r + 128.553*g + 24.966*b)/255.0
def sat(c):
    mx,mn = max(c[:3]), min(c[:3])
    return 0.0 if mx==0 else 100.0*(mx-mn)/mx

# scan601.py file row Y X0 X1   |   scan601.py file col X Y0 Y1
p, mode = sys.argv[1], sys.argv[2]
a = np.array(Image.open(p).convert('RGB')).astype(float)
if mode=='row':
    yy,x0,x1 = map(int, sys.argv[3:6]); px=a[yy,x0:x1]; co=range(x0,x1)
else:
    xx,y0,y1 = map(int, sys.argv[3:6]); px=a[y0:y1,xx]; co=range(y0,y1)
for c,v in zip(co,px):
    print(f"{c}\t{hexof(v)}\tY601={ylevel(v):7.1f}\tS={sat(v):5.1f}%")
