import sys, re, subprocess
# znb_track.py <video> <t0> <t1> <x> <y> <w> <h> [step_print]
vid, t0, t1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
x,y,w,h = map(int, sys.argv[4:8])
cmd = ["ffmpeg","-v","info","-copyts","-ss",str(t0),"-i",vid,"-to",str(t1),"-vsync","0",
       "-vf",f"crop={w}:{h}:{x}:{y},signalstats,metadata=print:file=-","-f","null","-"]
r = subprocess.run(cmd, capture_output=True, text=True, errors='replace')
txt = r.stdout + "\n" + r.stderr
rows=[]; cur=None
for line in txt.splitlines():
    m = re.match(r"frame:(\d+)\s+pts:\s*(-?\d+)\s+pts_time:([0-9.\-]+)", line.strip())
    if m:
        cur = {'t': float(m.group(3))}
        rows.append(cur); continue
    m = re.match(r"lavfi\.signalstats\.(\w+)=([0-9.\-]+)", line.strip())
    if m and cur is not None:
        cur[m.group(1)] = float(m.group(2))
print(f"# box {x},{y},{w}x{h}  frames={len(rows)}")
print(f"{'t':>9}{'YAVG':>8}{'YMIN':>7}{'YMAX':>7}{'SATAVG':>8}{'SATMAX':>8}{'HUEAVG':>8}{'UAVG':>7}{'VAVG':>7}")
for d in rows:
    print(f"{d['t']:>9.3f}{d.get('YAVG',0):>8.2f}{d.get('YMIN',0):>7.0f}{d.get('YMAX',0):>7.0f}{d.get('SATAVG',0):>8.2f}{d.get('SATMAX',0):>8.2f}{d.get('HUEAVG',0):>8.1f}{d.get('UAVG',0):>7.1f}{d.get('VAVG',0):>7.1f}")
