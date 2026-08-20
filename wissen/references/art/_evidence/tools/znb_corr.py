import sys, json
import numpy as np
from PIL import Image
def Y(p,b):
    a=np.asarray(Image.open(p).convert('RGB')).astype(np.float64)
    x,y,w,h=b; a=a[y:y+h,x:x+w]
    return 0.299*a[...,0]+0.587*a[...,1]+0.114*a[...,2]
spec=json.load(open(sys.argv[1],encoding='utf-8'))
print(f"{'box':<18}{'A':<14}{'B':<14}{'r':>8}")
for bn,b in spec['boxes'].items():
    A=Y(spec['A'],b); B=Y(spec['B'],b)
    a=(A-A.mean())/ (A.std()+1e-9); bb=(B-B.mean())/(B.std()+1e-9)
    r=float((a*bb).mean())
    print(f"{bn:<18}{spec['nameA']:<14}{spec['nameB']:<14}{r:>8.3f}")
