import sys, json, os
import numpy as np
from PIL import Image, ImageDraw

def luma(a): return 0.299*a[...,0]+0.587*a[...,1]+0.114*a[...,2]
def hsv(a):
    mx=a.max(-1)/255.; mn=a.min(-1)/255.; d=mx-mn
    r,g,b=a[...,0]/255.,a[...,1]/255.,a[...,2]/255.
    h=np.zeros_like(mx); m=d>1e-9
    dd=np.where(d==0,1,d)
    h=np.where(m&(mx==r),((g-b)/dd)%6,h); h=np.where(m&(mx==g),((b-r)/dd)+2,h); h=np.where(m&(mx==b),((r-g)/dd)+4,h)
    return h*60, np.where(mx==0,0,d/np.where(mx==0,1,mx))*100, mx*100
def circmed(H,W=None):
    a=np.deg2rad(H); 
    return (np.rad2deg(np.arctan2(np.sin(a).mean(), np.cos(a).mean()))+360)%360

def stats(path, box, smin=12):
    a=np.asarray(Image.open(path).convert('RGB')).astype(np.float64)
    x,y,w,h=box; a=a[y:y+h, x:x+w]
    Y=luma(a); H,S,V=hsv(a)
    m=S>smin
    hm = circmed(H[m]) if m.sum()>a.shape[0]*a.shape[1]*0.02 else float('nan')
    return dict(R=int(np.median(a[...,0])),G=int(np.median(a[...,1])),B=int(np.median(a[...,2])),
        Ymed=round(float(np.median(Y)),1), Ymean=round(float(Y.mean()),1),
        Yp05=round(float(np.percentile(Y,5)),1), Yp95=round(float(np.percentile(Y,95)),1),
        Ystd=round(float(Y.std()),1),
        Smed=round(float(np.median(S)),1), Smean=round(float(S.mean()),1),
        Sp95=round(float(np.percentile(S,95)),1),
        Hcirc=round(hm,1) if hm==hm else None,
        satpx=round(100*float(m.mean()),1),
        neut=round(float((a.max(-1)-a.min(-1)).mean()),1))

if __name__=='__main__':
    spec=json.load(open(sys.argv[1],encoding='utf-8'))
    imgs=spec['images']; boxes=spec['boxes']
    print(f"{'box':<18}{'state':<14}{'RGB':<15}{'Ymed':>6}{'Ymean':>6}{'Yp05':>6}{'Yp95':>6}{'Ystd':>6}{'Smed':>6}{'Smean':>6}{'Sp95':>6}{'Hue':>7}{'S>12%':>7}{'neut':>6}")
    for bn,b in boxes.items():
        for st,p in imgs.items():
            d=stats(p,b)
            print(f"{bn:<18}{st:<14}{str(d['R'])+','+str(d['G'])+','+str(d['B']):<15}{d['Ymed']:>6}{d['Ymean']:>6}{d['Yp05']:>6}{d['Yp95']:>6}{d['Ystd']:>6}{d['Smed']:>6}{d['Smean']:>6}{d['Sp95']:>6}{str(d['Hcirc']):>7}{d['satpx']:>7}{d['neut']:>6}")
        print(f"  box={b}")
    # visual: draw boxes on each image, save
    out=spec.get('out')
    if out:
        tiles=[]
        for st,p in imgs.items():
            im=Image.open(p).convert('RGB'); dr=ImageDraw.Draw(im)
            for bn,b in boxes.items():
                dr.rectangle([b[0],b[1],b[0]+b[2],b[1]+b[3]], outline=(0,255,0), width=4)
                dr.text((b[0]+6,b[1]+6), bn, fill=(0,255,0))
            tiles.append(im.resize((704,392)))
        sheet=Image.new('RGB',(704*len(tiles),392))
        for i,t in enumerate(tiles): sheet.paste(t,(i*704,0))
        sheet.save(out); print("wrote",out)
