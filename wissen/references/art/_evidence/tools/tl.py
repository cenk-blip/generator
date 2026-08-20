import sys, os, glob
import numpy as np
from PIL import Image

def luma(a): return 0.299*a[...,0]+0.587*a[...,1]+0.114*a[...,2]

def hsv(a):
    mx = a.max(axis=-1); mn = a.min(axis=-1); d = mx-mn
    r,g,b = a[...,0],a[...,1],a[...,2]
    h = np.zeros_like(mx); m = d>1e-9
    h = np.where(m&(mx==r), ((g-b)/np.where(d==0,1,d))%6, h)
    h = np.where(m&(mx==g), ((b-r)/np.where(d==0,1,d))+2, h)
    h = np.where(m&(mx==b), ((r-g)/np.where(d==0,1,d))+4, h)
    h*=60
    s = np.where(mx==0,0,d/np.where(mx==0,1,mx))*100
    return h,s,mx/255*100

d = sys.argv[1]
files = sorted(glob.glob(os.path.join(d,'*.jpg')))
print(f"{'t':>4} {'RGBfull':<14}{'Yf':>6}{'Sf':>6}{'Hf':>6} | {'RGBtop':<14}{'Yt':>6}{'St':>6}{'Ht':>6} | dE")
prev=None
im0 = np.asarray(Image.open(files[0]).convert('RGB'))
H0,W0 = im0.shape[:2]
top = (0, 0, W0, int(H0*0.18))
for i,f in enumerate(files):
    a = np.asarray(Image.open(f).convert('RGB')).astype(np.float64)
    t = a[top[1]:top[1]+top[3], top[0]:top[0]+top[2]]
    out=[]
    for reg in (a,t):
        Y=luma(reg); h,s,v = hsv(reg)
        out.append(( [int(np.median(reg[...,k])) for k in range(3)],
                     np.median(Y), np.median(s), np.median(h), reg.mean(axis=(0,1))))
    de = 0.0 if prev is None else float(np.abs(out[0][4]-prev).mean())
    prev = out[0][4]
    (rgb1,y1,s1,h1,_),(rgb2,y2,s2,h2,_) = out
    print(f"{i:>4} {str(rgb1):<14}{y1:>6.0f}{s1:>6.0f}{h1:>6.0f} | {str(rgb2):<14}{y2:>6.0f}{s2:>6.0f}{h2:>6.0f} | {de:5.1f}")
