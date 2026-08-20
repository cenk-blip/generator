import sys, json
import numpy as np
sys.path.insert(0,'.')
from probe import load, luma

def side_runs(a, Y, fieldY, thr_dark, along='col'):
    """For each scanline, width of the dark band at the LEADING and TRAILING
    edge of the object (first/last dark run adjacent to the field)."""
    lead=[]; trail=[]; leadc=[]; trailc=[]
    n = a.shape[1] if along=='col' else a.shape[0]
    for i in range(n):
        line = Y[:,i] if along=='col' else Y[i]
        px   = a[:,i] if along=='col' else a[i]
        obj = line < thr_dark
        # find object extent = between first and last dark pixel
        idx = np.nonzero(obj)[0]
        if idx.size < 4: continue
        s,e = idx[0], idx[-1]
        if s==0 or e==line.size-1: continue        # object touches border
        # leading run
        c=0
        while s+c<line.size and line[s+c]<thr_dark: c+=1
        if 0<c<line.size*0.4: lead.append(c); leadc.append(px[s:s+c].mean(axis=0))
        c=0
        while e-c>=0 and line[e-c]<thr_dark: c+=1
        if 0<c<line.size*0.4: trail.append(c); trailc.append(px[e-c+1:e+1].mean(axis=0))
    def summ(w,c):
        if not w: return None
        w=np.array(w); c=np.array(c)
        return (float(np.median(w)), [int(v) for v in c.mean(axis=0)],
                round(float(0.299*c.mean(axis=0)[0]+0.587*c.mean(axis=0)[1]+0.114*c.mean(axis=0)[2]),1),
                round(float(c.mean(axis=0).max()-c.mean(axis=0).min()),1))
    return summ(lead,leadc), summ(trail,trailc)

if __name__=='__main__':
    spec=json.load(open(sys.argv[1],encoding='utf-8'))
    print(f"{'name':<16}{'side':<8}{'w_med':>7}{'RGB':>18}{'Y':>7}{'neut':>6}")
    for e in spec:
        x,y,w,h=e['box']
        a=load(e['file'])[y:y+h,x:x+w]; Y=luma(a)
        fY = e.get('fieldY', float(np.percentile(Y,60)))
        thr = e.get('thr', fY*0.55)
        for along,names in (('col',('top','bottom')),('row',('left','right'))):
            l,t = side_runs(a,Y,fY,thr,along)
            for nm,d in zip(names,(l,t)):
                if d is None: print(f"{e['name']:<16}{nm:<8}   --"); continue
                print(f"{e['name']:<16}{nm:<8}{d[0]:>7}{str(d[1]):>18}{d[2]:>7}{d[3]:>6}")
        print()
