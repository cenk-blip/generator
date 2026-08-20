import sys, json
import numpy as np
sys.path.insert(0,'.')
from probe import load, luma

def runs_of(mask):
    out=[];c=0;s=0
    for i,m in enumerate(mask):
        if m:
            if c==0: s=i
            c+=1
        else:
            if c>0: out.append((s,c)); c=0
    if c>0: out.append((s,c))
    return out

def measure(path, box, axis, nscan=40):
    """For many parallel scanlines across an object box, find the darkest
    contiguous run per scanline (the outline), report its width and colour."""
    x,y,w,h = box
    a = load(path)[y:y+h, x:x+w]
    Y = luma(a)
    widths=[]; cols=[]; bodies=[]
    n = h if axis=='row' else w
    step = max(1, n//nscan)
    for i in range(0, n, step):
        line = Y[i] if axis=='row' else Y[:,i]
        px   = a[i] if axis=='row' else a[:,i]
        if line.size < 8: continue
        hi = np.percentile(line, 75)
        if hi < 25: continue                      # nothing bright enough to bound
        thr = min(hi*0.45, np.percentile(line,10)+12)
        rr = runs_of(line < thr)
        rr = [r for r in rr if r[0]>0 and r[0]+r[1]<line.size]   # interior only
        if not rr: continue
        s,c = max(rr, key=lambda r:r[1])
        if c > n*0.5: continue
        widths.append(c)
        cols.append(px[s:s+c].mean(axis=0))
        bodies.append(np.percentile(line,75))
    if not widths: return None
    widths=np.array(widths); cols=np.array(cols); bodies=np.array(bodies)
    med = int(np.median(widths))
    k = np.argsort(np.abs(widths-med))[:max(3,len(widths)//2)]
    c = cols[k].mean(axis=0)
    return dict(n=len(widths), w_med=float(np.median(widths)),
                w_p25=float(np.percentile(widths,25)), w_p75=float(np.percentile(widths,75)),
                rgb=[round(float(v),1) for v in c],
                Y=round(float(0.299*c[0]+0.587*c[1]+0.114*c[2]),1),
                neutrality=round(float(c.max()-c.min()),1),
                bodyY=round(float(np.median(bodies)),1))

if __name__=='__main__':
    spec=json.load(open(sys.argv[1],encoding='utf-8'))
    print(f"{'name':<18}{'axis':>5}{'n':>4}{'w_med':>7}{'w25':>5}{'w75':>5}{'outlineRGB':>20}{'Yout':>7}{'neut':>6}{'Ybody':>7}{'w/size%':>8}")
    for e in spec:
        d=measure(e['file'], e['box'], e.get('axis','row'))
        if not d: print(f"{e['name']:<18} -- no run --"); continue
        size = e['box'][3] if e.get('axis','row')=='row' else e['box'][2]
        size = e.get('size', size)
        print(f"{e['name']:<18}{e.get('axis','row'):>5}{d['n']:>4}{d['w_med']:>7}{d['w_p25']:>5}{d['w_p75']:>5}"
              f"{str([int(v) for v in d['rgb']]):>20}{d['Y']:>7}{d['neutrality']:>6}{d['bodyY']:>7}{100*d['w_med']/size:>8.1f}")
