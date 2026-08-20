"""mad.py spec.json — mean absolute per-pixel RGB difference for a box between
image pairs. Control pair (same state, different time) vs test pair (base vs fs).
If test ~= control, the asset in that box is unchanged between states."""
import sys, json
import numpy as np
from PIL import Image

def arr(p, b):
    a = np.asarray(Image.open(p).convert('RGB')).astype(np.float64)
    x, y, w, h = b
    return a[y:y+h, x:x+w]

spec = json.load(open(sys.argv[1], encoding='utf-8'))
pairs = spec['pairs']
print(f"{'box':<16}" + "".join(f"{n:<18}" for n in pairs))
for bn, b in spec['boxes'].items():
    out = []
    for n, (p, q) in pairs.items():
        d = np.abs(arr(p, b) - arr(q, b))
        out.append(f"MAD={d.mean():6.2f} p99={np.percentile(d,99):5.1f}")
    print(f"{bn:<16}" + "".join(f"{o:<18}" for o in out))
