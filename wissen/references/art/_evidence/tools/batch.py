import sys, json
import numpy as np
from PIL import Image
sys.path.insert(0,'.')
from probe import load, luma, rgb2hsv

def row(name, path, x,y,w,h):
    a = load(path)[y:y+h, x:x+w]
    Y = luma(a); H,S,V = rgb2hsv(a)
    r,g,b = [float(np.median(a[...,i])) for i in range(3)]
    return dict(name=name, box=f"{x},{y},{w}x{h}",
        RGB=f"{int(r)},{int(g)},{int(b)}",
        Ymed=round(float(np.median(Y)),1), Ymean=round(float(Y.mean()),1),
        Ymin=round(float(np.percentile(Y,1)),1), Ymax=round(float(np.percentile(Y,99)),1),
        Ystd=round(float(Y.std()),1),
        Smed=round(float(np.median(S)),1), Smean=round(float(S.mean()),1),
        Hmed=round(float(np.median(H)),1))

if __name__=='__main__':
    spec = json.load(open(sys.argv[1], encoding='utf-8'))
    print(f"{'name':<22}{'RGB':<16}{'Ymed':>6}{'Ymean':>7}{'Yp1':>6}{'Yp99':>6}{'Ystd':>6}{'Smed':>6}{'Smean':>7}{'Hmed':>7}   box")
    for e in spec:
        d = row(e['name'], e['file'], *e['box'])
        print(f"{d['name']:<22}{d['RGB']:<16}{d['Ymed']:>6}{d['Ymean']:>7}{d['Ymin']:>6}{d['Ymax']:>6}{d['Ystd']:>6}{d['Smed']:>6}{d['Smean']:>7}{d['Hmed']:>7}   {d['box']}")
