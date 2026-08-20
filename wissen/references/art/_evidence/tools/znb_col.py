import sys, json
import numpy as np
from PIL import Image
def hsv(a):
    mx=a.max(-1)/255.; mn=a.min(-1)/255.; d=mx-mn
    r,g,b=a[...,0]/255.,a[...,1]/255.,a[...,2]/255.
    h=np.zeros_like(mx); m=d>1e-9; dd=np.where(d==0,1,d)
    h=np.where(m&(mx==r),((g-b)/dd)%6,h); h=np.where(m&(mx==g),((b-r)/dd)+2,h); h=np.where(m&(mx==b),((r-g)/dd)+4,h)
    return h*60, np.where(mx==0,0,d/np.where(mx==0,1,mx))*100, mx*100
spec=json.load(open(sys.argv[1],encoding='utf-8'))
x,y,w,h=spec['box']
print(f"box {x},{y},{w}x{h}")
print(f"{'frame':<16}{'S>40&V>25 %':>12}{'S>60&V>25 %':>12}{'Ymed':>7}{'Smed_V25':>10}   Hue-Anteile (S>40,V>25) rot/gelb/gruen/cyan/blau/magenta %")
for nm,p in spec['images'].items():
    a=np.asarray(Image.open(p).convert('RGB')).astype(np.float64)[y:y+h, x:x+w]
    H,S,V=hsv(a); Y=0.299*a[...,0]+0.587*a[...,1]+0.114*a[...,2]
    vm=V>25
    m40=(S>40)&vm; m60=(S>60)&vm
    hh=H[m40]
    bins=[0,0,0,0,0,0]
    if hh.size:
        idx=((hh+30)%360//60).astype(int)
        for i in range(6): bins[i]=round(100*float((idx==i).mean()),1)
    print(f"{nm:<16}{100*m40.mean():>12.1f}{100*m60.mean():>12.1f}{np.median(Y):>7.1f}{np.median(S[vm]) if vm.any() else 0:>10.1f}   {bins}")
