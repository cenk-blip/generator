import sys, json
import numpy as np
sys.path.insert(0,'.')
from probe import load, luma, rgb2hsv
spec = json.load(open(sys.argv[1], encoding='utf-8'))
print(f"{'title':<14}{'thr':>5}{'%px':>7}  darkRGB        {'Hmed':>6}{'Hiqr':>6}{'Smed':>6}{'Ymed':>6}{'Ymin':>6}   brightRGB      {'Hmed':>6}{'Ymed':>6}")
for e in spec:
    x,y,w,h = e['box']
    a = load(e['file'])[y:y+h, x:x+w]
    Y = luma(a); H,S,V = rgb2hsv(a)
    thr = float(np.percentile(Y,10))
    m = Y <= thr
    hm = H[m]; sm = S[m]
    # hue circular spread via IQR on the dominant arc
    hs = np.sort(hm); iqr = float(np.percentile(hm,75)-np.percentile(hm,25))
    b = Y >= np.percentile(Y,97)
    print(f"{e['name']:<14}{thr:>5.0f}{100*m.mean():>7.1f}  "
          f"{str([int(a[...,i][m].mean()) for i in range(3)]):<14}"
          f"{np.median(hm):>6.0f}{iqr:>6.0f}{np.median(sm):>6.0f}{np.median(Y[m]):>6.0f}{Y.min():>6.0f}   "
          f"{str([int(a[...,i][b].mean()) for i in range(3)]):<14}"
          f"{np.median(H[b]):>6.0f}{np.median(Y[b]):>6.0f}")
