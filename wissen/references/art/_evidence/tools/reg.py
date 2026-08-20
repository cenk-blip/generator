"""reg.py spec.json -- region battery: mean, Y601 stats, S, darkest 0.5%, median-cut palette, LapVar.
Y601 = studio-swing BT.601 (16-235), identical to pal.py ylevel used across the evidence files."""
import sys, json
import numpy as np
from PIL import Image

def hexof(c): return '#%02X%02X%02X' % tuple(int(round(float(v))) for v in c[:3])

def ylevel_arr(a):
    return 16 + (65.481*a[...,0] + 128.553*a[...,1] + 24.966*a[...,2])/255.0

def ylevel(c):
    r,g,b = [float(v) for v in c[:3]]
    return 16 + (65.481*r + 128.553*g + 24.966*b)/255.0

def sat_arr(a):
    mx = a.max(axis=-1); mn = a.min(axis=-1)
    return np.where(mx==0, 0, 100.0*(mx-mn)/np.where(mx==0,1,mx))

def lapvar(a):
    g = 0.299*a[...,0] + 0.587*a[...,1] + 0.114*a[...,2]
    k = np.array([[0,1,0],[1,-4,1],[0,1,0]], float)
    h,w = g.shape
    if h<5 or w<5: return float('nan')
    out = np.zeros((h-2,w-2))
    for dy in range(3):
        for dx in range(3):
            if k[dy,dx]:
                out += k[dy,dx]*g[dy:dy+h-2, dx:dx+w-2]
    return float(out.var())

def quant(reg, n=6):
    im = Image.fromarray(reg.astype(np.uint8))
    q = im.quantize(colors=n, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    pal = q.getpalette()[:n*3]
    counts = sorted(q.getcolors(), reverse=True)
    tot = sum(c for c,_ in counts)
    out=[]
    for cnt, idx in counts:
        c = pal[idx*3:idx*3+3]
        out.append((hexof(c), 100.0*cnt/tot, ylevel(c),
                    0.0 if max(c)==0 else 100.0*(max(c)-min(c))/max(c)))
    return out

spec = json.load(open(sys.argv[1], encoding='utf-8'))
cache = {}
for e in spec:
    f = e['file']
    if f not in cache:
        cache[f] = np.array(Image.open(f).convert('RGB')).astype(float)
    a = cache[f]
    x,y,w,h = e['box']
    r = a[y:y+h, x:x+w]
    Y = ylevel_arr(r); S = sat_arr(r)
    flat = r.reshape(-1,3); yf = Y.reshape(-1)
    k = max(1, int(len(yf)*0.005))
    di = np.argsort(yf)[:k]
    dm = flat[di].mean(axis=0)
    amin = flat[int(np.argmin(yf))]
    amax = flat[int(np.argmax(yf))]
    print(f"\n== {e['name']}  [{x},{y},{w},{h}]  {f}")
    print(f"   mean={hexof(r.reshape(-1,3).mean(axis=0))} Ymean={Y.mean():.1f} Ymed={np.median(Y):.1f} "
          f"Yp05={np.percentile(Y,5):.1f} Yp95={np.percentile(Y,95):.1f}")
    print(f"   Smean={S.mean():.1f}% Smed={np.median(S):.1f}% Sp95={np.percentile(S,95):.1f}%  LapVar={lapvar(r):.1f}")
    print(f"   darkest0.5%={hexof(dm)} Y={ylevel(dm):.1f} | absmin={hexof(amin)} Y={ylevel(amin):.1f} "
          f"S={0 if max(amin)==0 else 100*(max(amin)-min(amin))/max(amin):.0f}% | max={hexof(amax)} Y={ylevel(amax):.1f}")
    for hx,pct,yl,s in quant(r):
        if pct >= 3:
            print(f"        {hx}  {pct:5.1f}%  Y={yl:6.1f}  S={s:5.1f}%")
