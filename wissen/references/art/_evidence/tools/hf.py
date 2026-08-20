import sys
import numpy as np
from PIL import Image

# hf_std = std of (Y - 5x5 boxblur(Y)). The metric used throughout pragmatic.md.
# 0.5 = mathematically smooth, 8-15 = painted structure/detail, >20 = grain.

def boxblur(a, k=5):
    p = k // 2
    ap = np.pad(a, p, mode='edge')
    c = np.cumsum(np.cumsum(ap, axis=0), axis=1)
    c = np.pad(c, ((1, 0), (1, 0)))
    H, W = a.shape
    return (c[k:k+H, k:k+W] - c[0:H, k:k+W] - c[k:k+H, 0:W] + c[0:H, 0:W]) / (k * k)


def luma(a):
    return 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]


def hf_std(path, box=None):
    a = np.asarray(Image.open(path).convert('RGB')).astype(np.float64)
    if box:
        x, y, w, h = box
        a = a[y:y+h, x:x+w]
    Y = luma(a)
    return float((Y - boxblur(Y)).std()), float(np.median(Y)), a


if __name__ == '__main__':
    path = sys.argv[1]
    box = list(map(int, sys.argv[2:6])) if len(sys.argv) > 5 else None
    s, ym, _ = hf_std(path, box)
    print(f"hf_std={s:.2f}  Y_median={ym:.1f}")
