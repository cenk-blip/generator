import sys, json, math
import numpy as np
sys.path.insert(0,'.')
from probe import load, luma

def shadow(path, box, fieldbox):
    x,y,w,h = box
    a = load(path)[y:y+h, x:x+w]
    fx,fy,fw,fh = fieldbox
    f = load(path)[fy:fy+fh, fx:fx+fw]
    fmean = f.reshape(-1,3).mean(axis=0)
    fY = luma(f).mean()
    d = np.abs(a-fmean).sum(axis=-1)
    obj = d > 60                                    # anything that is not the field
    Y = luma(a)
    sat = (a.max(axis=-1)-a.min(axis=-1))
    # shadow = darker than field, but low chroma difference direction: desaturated + dark
    shad = obj & (Y < fY-35) & (sat < 70)
    ys,xs = np.nonzero(obj); ocx, ocy = xs.mean(), ys.mean()
    if shad.sum() < 30: return None
    ys2,xs2 = np.nonzero(shad); scx, scy = xs2.mean(), ys2.mean()
    dx, dy = scx-ocx, scy-ocy
    span = math.hypot(xs.std()*2, ys.std()*2)
    ang = math.degrees(math.atan2(-dy,dx))%360
    clock = ((90-ang)/30)%12
    shY = Y[shad].mean()
    return dict(objpx=int(obj.sum()), shadpx=int(shad.sum()),
        dx=round(dx,1), dy=round(dy,1), clock=round(clock,1),
        offset_pct_of_obj=round(100*math.hypot(dx,dy)/max(span,1),1),
        shadow_Y=round(float(shY),1), field_Y=round(float(fY),1),
        drop=round(float(fY-shY),1),
        shadow_RGB=[int(v) for v in a[shad].mean(axis=0)],
        field_RGB=[int(v) for v in fmean])

if __name__=='__main__':
    spec = json.load(open(sys.argv[1], encoding='utf-8'))
    for e in spec:
        r = shadow(e['file'], e['box'], e['field'])
        print(f"{e['name']:<16}", json.dumps(r))
