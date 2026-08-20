import sys, json, os
import numpy as np
from PIL import Image

def luma(a): return 0.299*a[...,0]+0.587*a[...,1]+0.114*a[...,2]

def hsv(a):
    a = a/255.0
    mx = a.max(axis=-1); mn = a.min(axis=-1); d = mx-mn
    r,g,b = a[...,0],a[...,1],a[...,2]
    h = np.zeros_like(mx); m = d>1e-9
    h = np.where(m&(mx==r), ((g-b)/np.where(d==0,1,d))%6, h)
    h = np.where(m&(mx==g), ((b-r)/np.where(d==0,1,d))+2, h)
    h = np.where(m&(mx==b), ((r-g)/np.where(d==0,1,d))+4, h)
    h*=60
    s = np.where(mx==0,0,d/np.where(mx==0,1,mx))*100
    return h,s,mx*100

def boxblur(a,k=5):
    p=k//2; ap=np.pad(a,p,mode='edge')
    c=np.cumsum(np.cumsum(ap,axis=0),axis=1); c=np.pad(c,((1,0),(1,0)))
    H,W=a.shape
    return (c[k:k+H,k:k+W]-c[0:H,k:k+W]-c[k:k+H,0:W]+c[0:H,0:W])/(k*k)

def circmed(h):
    ang = np.deg2rad(h.ravel())
    return float(np.rad2deg(np.arctan2(np.sin(ang).mean(), np.cos(ang).mean()))%360)

def stat(path, box, dark=None):
    a = np.asarray(Image.open(path).convert('RGB')).astype(np.float64)
    x,y,w,h = box
    a = a[y:y+h, x:x+w]
    Y = luma(a); H,S,V = hsv(a)
    if dark is not None:  # keep only darkest `dark` fraction (field under symbols)
        thr = np.percentile(Y, dark*100)
        m = Y<=thr
        a2 = a[m]; Y2=Y[m]; H2=H[m]; S2=S[m]
    else:
        a2 = a.reshape(-1,3); Y2=Y.ravel(); H2=H.ravel(); S2=S.ravel()
    return dict(
        RGB=[int(np.median(a2[:,i])) for i in range(3)],
        Ymed=round(float(np.median(Y2)),1), Ymean=round(float(Y2.mean()),1),
        Yp5=round(float(np.percentile(Y2,5)),1), Yp95=round(float(np.percentile(Y2,95)),1),
        Ystd=round(float(Y2.std()),1),
        Smed=round(float(np.median(S2)),1), Hmed=round(circmed(H2),1),
        hf=round(float((Y-boxblur(Y)).std()),2))

if __name__=='__main__':
    spec = json.load(open(sys.argv[1], encoding='utf-8'))
    boxes = spec['boxes']; states = spec['states']
    dark = spec.get('dark')
    names = list(states.keys())
    print(f"{'box':<12}{'x,y,w,h':<20}" + "".join(f"{n:<44}" for n in names))
    print(f"{'':<12}{'':<20}" + "".join(f"{'RGB':<16}{'Ymed':>6}{'Ystd':>6}{'S':>6}{'H':>6}{'hf':>6}"[:44] for n in names))
    for bn, box in boxes.items():
        d = dark.get(bn) if dark else None
        cells=[]
        for n in names:
            s = stat(states[n], box, d)
            cells.append(f"{str(s['RGB']):<16}{s['Ymed']:>6}{s['Ystd']:>6}{s['Smed']:>6.0f}{s['Hmed']:>6.0f}{s['hf']:>6}")
        print(f"{bn:<12}{str(box):<20}" + "".join(f"{c:<44}" for c in cells))
