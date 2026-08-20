import sys, os, json
import numpy as np
from PIL import Image

def load(p):
    im = Image.open(p).convert('RGB')
    return np.asarray(im).astype(np.float64)

def luma(a):  # BT.601 Y' like ffmpeg signalstats (limited range 16-235 -> we use full 0-255 Y')
    return 0.299*a[...,0] + 0.587*a[...,1] + 0.114*a[...,2]

def rgb2hsv(a):
    r,g,b = a[...,0]/255., a[...,1]/255., a[...,2]/255.
    mx = np.max(a,axis=-1)/255.; mn = np.min(a,axis=-1)/255.
    d = mx-mn
    h = np.zeros_like(mx)
    m = d>1e-9
    idx = (mx==r/1.0*1.0)&m
    # compute per-channel safely
    h = np.where(m & (mx==r), ((g-b)/np.where(d==0,1,d))%6, h)
    h = np.where(m & (mx==g), ((b-r)/np.where(d==0,1,d))+2, h)
    h = np.where(m & (mx==b), ((r-g)/np.where(d==0,1,d))+4, h)
    h = h*60
    s = np.where(mx==0, 0, d/np.where(mx==0,1,mx))
    v = mx
    return h, s*100, v*100

def cmd_crop(args):
    src, x, y, w, h, out = args[0], *map(int,args[1:5]), args[5]
    scale = float(args[6]) if len(args)>6 else 1.0
    im = Image.open(src).convert('RGB').crop((x,y,x+w,y+h))
    if scale!=1.0:
        im = im.resize((int(w*scale), int(h*scale)), Image.NEAREST)
    im.save(out)
    print(out, im.size)

def cmd_stats(args):
    src, x, y, w, h = args[0], *map(int,args[1:5])
    a = load(src)[y:y+h, x:x+w]
    Y = luma(a); H,S,V = rgb2hsv(a)
    print(json.dumps({
      'region':[x,y,w,h],
      'RGB_mean':[round(float(a[...,i].mean()),1) for i in range(3)],
      'RGB_median':[round(float(np.median(a[...,i])),1) for i in range(3)],
      'Y_mean':round(float(Y.mean()),1),'Y_median':round(float(np.median(Y)),1),
      'Y_min':round(float(Y.min()),1),'Y_max':round(float(Y.max()),1),
      'Y_p05':round(float(np.percentile(Y,5)),1),'Y_p95':round(float(np.percentile(Y,95)),1),
      'Y_std':round(float(Y.std()),1),
      'S_mean':round(float(S.mean()),1),'S_median':round(float(np.median(S)),1),
      'S_p95':round(float(np.percentile(S,95)),1),
      'V_mean':round(float(V.mean()),1),
      'H_median':round(float(np.median(H)),1),
    }))

def cmd_scan(args):
    # scan a row or col: probe.py scan file row Y X0 X1  | probe.py scan file col X Y0 Y1
    src, mode = args[0], args[1]
    a = load(src)
    if mode=='row':
        yy, x0, x1 = map(int,args[2:5])
        px = a[yy, x0:x1]; coords=list(range(x0,x1))
    else:
        xx, y0, y1 = map(int,args[2:5])
        px = a[y0:y1, xx]; coords=list(range(y0,y1))
    Y = luma(px)
    for c,p,y in zip(coords, px, Y):
        print(f"{c}\t{int(p[0]):3d} {int(p[1]):3d} {int(p[2]):3d}\tY={y:6.1f}")

def cmd_darkest(args):
    # darkest N pixels in region + their hue -> outline colour test
    src, x,y,w,h = args[0], *map(int,args[1:5])
    n = int(args[5]) if len(args)>5 else 200
    a = load(src)[y:y+h, x:x+w].reshape(-1,3)
    Y = luma(a)
    idx = np.argsort(Y)[:n]
    sel = a[idx]
    H,S,V = rgb2hsv(sel.reshape(-1,1,3))
    print(json.dumps({
      'n':n,'Y_of_darkest':round(float(Y[idx].min()),1),
      'Y_mean_darkest':round(float(Y[idx].mean()),1),
      'RGB_mean_darkest':[round(float(sel[:,i].mean()),1) for i in range(3)],
      'S_mean_darkest':round(float(S.mean()),1),
      'H_median_darkest':round(float(np.median(H)),1),
      'neutrality_maxminus_min':round(float((sel.max(axis=1)-sel.min(axis=1)).mean()),1),
    }))

def cmd_hist(args):
    src, x,y,w,h = args[0], *map(int,args[1:5])
    a = load(src)[y:y+h, x:x+w]
    Y = luma(a)
    hist,edges = np.histogram(Y, bins=16, range=(0,256))
    tot = hist.sum()
    for i,c in enumerate(hist):
        print(f"Y {int(edges[i]):3d}-{int(edges[i+1]):3d}: {100*c/tot:5.1f}%  {'#'*int(60*c/max(hist.max(),1))}")

def cmd_edgewidth(args):
    """Measure dark-outline run lengths along many scanlines in a region.
    Outline = run of pixels whose Y is below (local_bg_Y - drop)."""
    src, x,y,w,h = args[0], *map(int,args[1:5])
    drop = float(args[5]) if len(args)>5 else 40
    a = load(src)[y:y+h, x:x+w]
    Y = luma(a)
    runs=[]
    for r in range(Y.shape[0]):
        row = Y[r]
        thr = np.percentile(row, 70) - drop
        mask = row < thr
        cnt=0
        for m in mask:
            if m: cnt+=1
            else:
                if cnt>0: runs.append(cnt)
                cnt=0
        if cnt>0: runs.append(cnt)
    runs=np.array(runs) if runs else np.array([0])
    print(json.dumps({'n_runs':int(len(runs)),'median':float(np.median(runs)),
        'p25':float(np.percentile(runs,25)),'p75':float(np.percentile(runs,75)),
        'max':int(runs.max())}))

if __name__=='__main__':
    globals()['cmd_'+sys.argv[1]](sys.argv[2:])
