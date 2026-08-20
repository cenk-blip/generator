"""pal.py spec.json — hue histogram of the symbol pixels inside one box,
aggregated over many frames of one state. Symbol pixels = S>=smin and Y>=ymin.
Same box in every state, so any shift is a state-level recolour."""
import sys, json, glob, os
import numpy as np
from PIL import Image

def luma(a): return 0.299*a[...,0]+0.587*a[...,1]+0.114*a[...,2]

def hsv(a):
    a = a/255.0
    mx = a.max(axis=-1); mn = a.min(axis=-1); d = mx-mn
    r,g,b = a[...,0],a[...,1],a[...,2]
    h = np.zeros_like(mx); m = d > 1e-9
    h = np.where(m&(mx==r), ((g-b)/np.where(d==0,1,d))%6, h)
    h = np.where(m&(mx==g), ((b-r)/np.where(d==0,1,d))+2, h)
    h = np.where(m&(mx==b), ((r-g)/np.where(d==0,1,d))+4, h)
    return h*60, np.where(mx==0,0,d/np.where(mx==0,1,mx))*100, mx*100

spec = json.load(open(sys.argv[1], encoding='utf-8'))
x,y,w,h = spec['box']; sc = spec.get('scale',1.0)
x,y,w,h = [int(v*sc) for v in (x,y,w,h)]
smin = spec.get('smin',45); ymin = spec.get('ymin',70)
bins = np.arange(0,361,30)
for name, sel in spec['states'].items():
    files=[]
    for d, rngs in sel.items():
        fs = sorted(glob.glob(os.path.join(d,'*.jpg')))
        for a,b in rngs:
            files += [f for i,f in enumerate(fs) if a<=i<=b]
    H=[];S=[];Y=[]
    for f in files:
        a = np.asarray(Image.open(f).convert('RGB')).astype(np.float64)[y:y+h, x:x+w]
        hh,ss,vv = hsv(a); yy = luma(a)
        m = (ss>=smin)&(yy>=ymin)
        H.append(hh[m]); S.append(ss[m]); Y.append(yy[m])
    H=np.concatenate(H); S=np.concatenate(S); Y=np.concatenate(Y)
    hist,_ = np.histogram(H, bins=bins)
    hist = 100*hist/hist.sum()
    print(f"{name}  n_frames={len(files)}  n_px={len(H)}  S_med={np.median(S):.1f} S_p90={np.percentile(S,90):.1f} Y_med={np.median(Y):.1f}")
    print("   " + " ".join(f"{int(bins[i]):>3}-{int(bins[i+1]):<3}:{hist[i]:5.1f}%" for i in range(len(hist))))
