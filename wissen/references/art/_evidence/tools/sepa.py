import sys, json
import numpy as np
sys.path.insert(0,'.')
from probe import load, luma, rgb2hsv
spec = json.load(open(sys.argv[1], encoding='utf-8'))
print(f"{'name':<16}{'fieldY':>7}{'fieldS':>7}{'objY':>6}{'objS':>6}{'dY':>6}{'dS':>6}{'objYp05':>8}{'objYp95':>8}{'span':>6}")
for e in spec:
    fx,fy,fw,fh = e['field']
    f = load(e['file'])[fy:fy+fh, fx:fx+fw]
    fm = f.reshape(-1,3).mean(axis=0); fY = float(np.median(luma(f)))
    _,fS,_ = rgb2hsv(f); fS = float(np.median(fS))
    x,y,w,h = e['box']
    a = load(e['file'])[y:y+h, x:x+w]
    d = np.abs(a-fm).sum(axis=-1); m = d>70
    Y = luma(a); H,S,V = rgb2hsv(a)
    if m.sum()<100: print(e['name'],'no obj'); continue
    oY=float(np.median(Y[m])); oS=float(np.median(S[m]))
    p5=float(np.percentile(Y[m],5)); p95=float(np.percentile(Y[m],95))
    print(f"{e['name']:<16}{fY:>7.0f}{fS:>7.0f}{oY:>6.0f}{oS:>6.0f}{oY-fY:>6.0f}{oS-fS:>6.0f}{p5:>8.0f}{p95:>8.0f}{p95-p5:>6.0f}")
