"""si.py  <file> <t0> <dur> [x y w h]
Runs ffmpeg showinfo over a time window (optionally on a crop) and prints
pts_time, plane means (Y,U,V), plane stdev and a dup flag from the checksum.
No image files are written; PTS come straight from the decoder.
"""
import sys, subprocess, re

f, t0, dur = sys.argv[1], sys.argv[2], sys.argv[3]
crop = ''
if len(sys.argv) > 7:
    x, y, w, h = sys.argv[4:8]
    crop = f"crop={w}:{h}:{x}:{y},"
end = str(float(t0) + float(dur))  # -copyts makes -t behave as an end timestamp
cmd = ['ffmpeg', '-hide_banner', '-ss', t0, '-copyts', '-i', f, '-t', end,
       '-vsync', '0', '-vf', crop + 'showinfo', '-f', 'null', '-']
p = subprocess.run(cmd, capture_output=True, text=True, errors='replace')
rx = re.compile(r'pts_time:([0-9.]+).*?checksum:([0-9A-F]+).*?mean:\[(\d+) (\d+) (\d+)\] stdev:\[([\d.]+) ([\d.]+) ([\d.]+)\]')
rows = []
for m in rx.finditer(p.stderr):
    rows.append((float(m.group(1)), m.group(2),
                 int(m.group(3)), int(m.group(4)), int(m.group(5)),
                 float(m.group(6)), float(m.group(7)), float(m.group(8))))
prev = None
print("pts_s      dt_ms   Y   U   V   Ystd  dup")
for t, ck, Y, U, V, ys, us, vs in rows:
    dup = 'DUP' if prev and prev[1] == ck else ''
    dt = '' if prev is None else f"{(t-prev[0])*1000:6.1f}"
    print(f"{t:8.4f} {dt}  {Y:3d} {U:3d} {V:3d} {ys:6.1f}  {dup}")
    prev = (t, ck)
print(f"# n={len(rows)}", file=sys.stderr)
