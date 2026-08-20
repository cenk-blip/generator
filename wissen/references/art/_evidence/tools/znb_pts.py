import sys, os, re, subprocess, json, shutil
import numpy as np
from PIL import Image
# znb_pts.py <video> <t0> <dur> <outdir> [scale_w]
vid, t0, dur, outdir = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
sw = int(sys.argv[5]) if len(sys.argv)>5 else 529
os.makedirs(outdir, exist_ok=True)
for f in os.listdir(outdir):
    if f.endswith('.jpg'): os.remove(os.path.join(outdir,f))
sh = int(sw*1178/2114)
cmd = ["ffmpeg","-v","info","-copyts","-ss",str(t0),"-i",vid,"-t",str(dur),"-vsync","0",
       "-vf",f"scale={sw}:{sh},showinfo","-q:v","2",os.path.join(outdir,"p_%04d.jpg")]
r = subprocess.run(cmd, capture_output=True, text=True, errors='replace')
pts = re.findall(r"n:\s*(\d+).*?pts_time:([0-9.]+)", r.stderr)
out = [(int(n), float(t)) for n,t in pts]
json.dump(out, open(os.path.join(outdir,"pts.json"),"w"))
print(f"frames={len(out)} first={out[0] if out else None} last={out[-1] if out else None}")
