import sys, json, math
import numpy as np
sys.path.insert(0,'.')
from probe import load, luma, rgb2hsv

def lightdir(path, box, pct=3):
    """Centroid of the brightest `pct`% pixels inside the box, as offset from box
    centre in units of half-box-width/height. (+x = right, +y = down).
    Reported as clock direction + normalised radius."""
    x,y,w,h = box
    a = load(path)[y:y+h, x:x+w]
    Y = luma(a)
    mn = a.min(axis=-1)
    m = mn >= 200                      # true near-white specular only
    thr = 200.0
    if m.sum() < 0.001*Y.size:         # fallback: brightest pct%
        thr = np.percentile(Y, 100-pct); m = Y >= thr
    ys, xs = np.nonzero(m)
    cx = xs.mean()/(w-1)*2-1
    cy = ys.mean()/(h-1)*2-1
    r  = math.hypot(cx,cy)
    ang = (math.degrees(math.atan2(-cy, cx)))%360   # 0=right, 90=up
    clock = ((90-ang)/30)%12
    return round(cx,3), round(cy,3), round(r,3), round(ang,1), round(clock,1), round(float(thr),1)

def grain(path, box):
    """High-pass std inside a box, and after a 2x downsample (to separate
    pixel-level grain from painted detail)."""
    x,y,w,h = box
    a = load(path)[y:y+h, x:x+w]
    Y = luma(a)
    lap = 4*Y[1:-1,1:-1]-Y[:-2,1:-1]-Y[2:,1:-1]-Y[1:-1,:-2]-Y[1:-1,2:]
    Y2 = (Y[:h//2*2:2,:w//2*2:2]+Y[1:h//2*2:2,:w//2*2:2]+Y[:h//2*2:2,1:w//2*2:2]+Y[1:h//2*2:2,1:w//2*2:2])/4
    lap2 = 4*Y2[1:-1,1:-1]-Y2[:-2,1:-1]-Y2[2:,1:-1]-Y2[1:-1,:-2]-Y2[1:-1,2:]
    return round(float(lap.std()),2), round(float(lap2.std()),2), round(float(Y.std()),2)

if __name__=='__main__':
    mode = sys.argv[1]
    spec = json.load(open(sys.argv[2], encoding='utf-8'))
    if mode=='light':
        print(f"{'name':<16}{'dx':>7}{'dy':>7}{'r':>7}{'deg':>7}{'clock':>7}{'thrY':>7}")
        for e in spec:
            cx,cy,r,ang,clock,thr = lightdir(e['file'], e['box'])
            print(f"{e['name']:<16}{cx:>7}{cy:>7}{r:>7}{ang:>7}{clock:>7}{thr:>7}")
    else:
        print(f"{'name':<16}{'hp_std':>8}{'hp2_std':>9}{'Ystd':>8}")
        for e in spec:
            g = grain(e['file'], e['box'])
            print(f"{e['name']:<16}{g[0]:>8}{g[1]:>9}{g[2]:>8}")
