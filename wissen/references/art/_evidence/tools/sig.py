import sys, json
import numpy as np
from PIL import Image
sys.path.insert(0,'.')
from probe import load, luma, rgb2hsv

def hue_bins(H,S,V):
    m = (S>25)&(V>15)
    if m.sum()<50: return [], 0.0
    h = H[m]
    hist,_ = np.histogram(h, bins=12, range=(0,360))
    tot = hist.sum()
    order = np.argsort(hist)[::-1]
    top = [(int(order[i]*30), round(100*hist[order[i]]/tot,1)) for i in range(3)]
    conc = round(100*(hist[order[0]]+hist[order[1]])/tot,1)
    return top, conc

def highfreq(Y):
    # mean abs 2nd derivative -> texture/grain energy, normalised by contrast
    lap = np.abs(4*Y[1:-1,1:-1]-Y[:-2,1:-1]-Y[2:,1:-1]-Y[1:-1,:-2]-Y[1:-1,2:])
    return round(float(lap.mean()),2)

def sig(path, box):
    x,y,w,h = box
    a = load(path)[y:y+h, x:x+w]
    Y = luma(a); H,S,V = rgb2hsv(a)
    n = Y.size
    mn = a.min(axis=-1); mx = a.max(axis=-1)
    gloss = 100*float((mn>=225).sum())/n                  # true white specular
    hot   = 100*float((mx>=250).sum())/n                  # any channel clipped
    deep  = 100*float((mx<=55).sum())/n                   # crushed dark
    top, conc = hue_bins(H,S,V)
    return dict(gloss=round(gloss,2), hot=round(hot,2), deep=round(deep,2),
                hf=highfreq(Y), Smed=round(float(np.median(S)),1),
                Vmed=round(float(np.median(V)),1),
                Ymed=round(float(np.median(Y)),1),
                Yp05=round(float(np.percentile(Y,5)),1),
                Yp95=round(float(np.percentile(Y,95)),1),
                top=top, conc=conc)

if __name__=='__main__':
    spec = json.load(open(sys.argv[1], encoding='utf-8'))
    print(f"{'name':<16}{'Ymed':>5}{'Yp05':>6}{'Yp95':>6}{'Smed':>6}{'Vmed':>6}{"spec%":>7}{'hot%':>6}{'deep%':>7}{'hf':>7}{'hueconc%':>9}  top-hues")
    for e in spec:
        d = sig(e['file'], e['box'])
        t = " ".join(f"{a}deg:{b}%" for a,b in d['top'])
        print(f"{e['name']:<16}{d['Ymed']:>5}{d['Yp05']:>6}{d['Yp95']:>6}{d['Smed']:>6}{d['Vmed']:>6}{d['gloss']:>7}{d['hot']:>6}{d['deep']:>7}{d['hf']:>7}{d['conc']:>9}  {t}")
