// FrameSlice9 — bringt einen generierten Chroma-Key-Rahmen auf exakte Randbreite und exaktes
// Seitenverhaeltnis, ohne die Kunst zu verzerren.
//
// Warum: Bildmodelle koennen Proportionen nicht befolgen. Gemessen ueber viele Versuche liefern
// sie 16-26 % Randbreite, egal wie man fragt. Also: Aussehen generieren, Geometrie rechnen.
//
// Verfahren
//   1. Oeffnung und Aussenkante messen (Median-Kanten, nie eine einzelne Scanzeile).
//   2. Das ganze Bild GLEICHMAESSIG skalieren, bis die Schiene die Zielstaerke hat.
//      Gleichmaessig heisst: runde Formen bleiben rund, Ecken bleiben unverzerrt.
//   3. Die Oeffnung wieder auf Zielgroesse bringen, indem NUR gleichfoermige Schienenabschnitte
//      in ihrer Laengsrichtung wiederholt werden. Eine Spalte gilt als gleichfoermig, wenn sie
//      in Ober- UND Unterschiene praktisch identisch zur Nachbarspalte ist; analog fuer Zeilen
//      in linker und rechter Schiene. Ornamente, Schrauben, Anzeigen bleiben dadurch unberuehrt.
//   4. Nachmessen.
//
// Aufruf (PowerShell):
//   Add-Type -Path "<skill>\tools\FrameSlice9.cs" -ReferencedAssemblies System.Drawing
//   [FrameSlice9]::Go("in.png","out.png", zielBreite, zielHoehe, randPx)
//
// Der Key wird als Magenta erkannt (r>=200, b>=200, g<=90). Fuer andere Keyfarben KeyTest
// anpassen — aber nie eine Farbregel benutzen, wo der Rahmen selbst diese Farbe traegt.

using System;
using System.Drawing;
using System.Drawing.Imaging;
using System.Drawing.Drawing2D;

public class FrameSlice9 {
  static byte[] px; static int W, H, st;

  static bool Key(int x, int y) { int o = y*st + x*4; return px[o+2] >= 200 && px[o] >= 200 && px[o+1] <= 90; }

  static void Grab(Bitmap b) {
    W = b.Width; H = b.Height;
    BitmapData bd = b.LockBits(new Rectangle(0,0,W,H), ImageLockMode.ReadOnly, PixelFormat.Format32bppArgb);
    st = bd.Stride; px = new byte[st*H];
    System.Runtime.InteropServices.Marshal.Copy(bd.Scan0, px, 0, px.Length);
    b.UnlockBits(bd);
  }

  // {innenLinks, innenRechts, innenOben, innenUnten, aussenLinks, aussenRechts, aussenOben, aussenUnten}
  static int[] Rect() {
    int cx = W/2, cy = H/2, n = H/2, m = W/2;
    int[] Ls = new int[n], Rs = new int[n], Ts = new int[m], Bs = new int[m];
    for (int k = 0; k < n; k++) {
      int y = cy - n/2 + k, L = 0, R = W-1;
      for (int x = cx; x >= 0; x--) if (!Key(x,y)) { L = x+1; break; }
      for (int x = cx; x <  W; x++) if (!Key(x,y)) { R = x-1; break; }
      Ls[k] = L; Rs[k] = R;
    }
    for (int k = 0; k < m; k++) {
      int x = cx - m/2 + k, T = 0, B = H-1;
      for (int y = cy; y >= 0; y--) if (!Key(x,y)) { T = y+1; break; }
      for (int y = cy; y <  H; y++) if (!Key(x,y)) { B = y-1; break; }
      Ts[k] = T; Bs[k] = B;
    }
    Array.Sort(Ls); Array.Sort(Rs); Array.Sort(Ts); Array.Sort(Bs);
    int oL = W, oR = 0, oT = H, oB = 0;
    for (int y = 0; y < H; y++) for (int x = 0; x < W; x++) {
      if (Key(x,y)) continue;
      if (x < oL) oL = x; if (x > oR) oR = x; if (y < oT) oT = y; if (y > oB) oB = y;
    }
    return new int[]{ Ls[n/2], Rs[n/2], Ts[m/2], Bs[m/2], oL, oR, oT, oB };
  }

  // verteilt die fehlende Laenge gleichmaessig auf die gleichfoermigen Positionen
  static int[] Spread(bool[] plain, int lo, int hi, int extra) {
    int np = 0; for (int i = lo; i < hi; i++) if (plain[i]) np++;
    int[] add = new int[plain.Length];
    if (np == 0) { for (int i = lo; i < hi; i++) plain[i] = true; np = hi - lo; }
    double acc = 0, per = (double)extra / np;
    for (int i = lo; i < hi; i++) {
      if (!plain[i]) continue;
      acc += per; int t = (int)Math.Floor(acc); add[i] = t; acc -= t;
    }
    int sum = 0; for (int i = 0; i < add.Length; i++) sum += add[i];
    for (int i = lo; i < hi && sum < extra; i++) if (plain[i]) { add[i]++; sum++; }
    return add;
  }

  public static string Go(string inp, string outp, int Sw, int Sh, int bT) {
    Bitmap src = new Bitmap(inp); Grab(src);
    int[] r = Rect();
    int bMax = Math.Max(Math.Max(r[0]-r[4], r[5]-r[1]), Math.Max(r[2]-r[6], r[7]-r[3]));
    double f = (double)bT / bMax;
    int W2 = (int)Math.Round(W*f), H2 = (int)Math.Round(H*f);
    Bitmap sc = new Bitmap(W2, H2, PixelFormat.Format32bppArgb);
    using (Graphics g = Graphics.FromImage(sc)) {
      g.InterpolationMode = InterpolationMode.HighQualityBicubic;
      g.PixelOffsetMode = PixelOffsetMode.HighQuality;
      g.DrawImage(src, 0, 0, W2, H2);
    }
    src.Dispose(); Grab(sc);
    r = Rect();
    int iL = r[0], iR = r[1], iT = r[2], iB = r[3], oL = r[4], oR = r[5], oT = r[6], oB = r[7];
    int ow = iR - iL, oh = iB - iT, dW = Sw - ow, dH = Sh - oh;
    if (dW < 0 || dH < 0) return "Zielgroesse zu klein, Oeffnung ist schon " + ow + "x" + oh;

    bool[] pc = new bool[W];
    for (int x = iL; x < iR; x++) {
      long s = 0; int c = 0;
      for (int y = oT; y < iT; y++) { int a = y*st+x*4, b2 = y*st+(x+1)*4;
        s += Math.Abs(px[a]-px[b2]) + Math.Abs(px[a+1]-px[b2+1]) + Math.Abs(px[a+2]-px[b2+2]); c += 3; }
      for (int y = iB+1; y <= oB; y++) { int a = y*st+x*4, b2 = y*st+(x+1)*4;
        s += Math.Abs(px[a]-px[b2]) + Math.Abs(px[a+1]-px[b2+1]) + Math.Abs(px[a+2]-px[b2+2]); c += 3; }
      if (c > 0 && (double)s/c < 2.0) pc[x] = true;
    }
    bool[] pr = new bool[H];
    for (int y = iT; y < iB; y++) {
      long s = 0; int c = 0;
      for (int x = oL; x < iL; x++) { int a = y*st+x*4, b2 = (y+1)*st+x*4;
        s += Math.Abs(px[a]-px[b2]) + Math.Abs(px[a+1]-px[b2+1]) + Math.Abs(px[a+2]-px[b2+2]); c += 3; }
      for (int x = iR+1; x <= oR; x++) { int a = y*st+x*4, b2 = (y+1)*st+x*4;
        s += Math.Abs(px[a]-px[b2]) + Math.Abs(px[a+1]-px[b2+1]) + Math.Abs(px[a+2]-px[b2+2]); c += 3; }
      if (c > 0 && (double)s/c < 2.0) pr[y] = true;
    }

    int[] addC = Spread(pc, iL, iR, dW), addR = Spread(pr, iT, iB, dH);
    int W3 = W + dW, H3 = H + dH;
    int[] colMap = new int[W3]; int p = 0;
    for (int x = 0; x < W; x++) { colMap[p++] = x; for (int k = 0; k < addC[x] && p < W3; k++) colMap[p++] = x; }
    while (p < W3) colMap[p++] = W-1;
    int[] rowMap = new int[H3]; p = 0;
    for (int y = 0; y < H; y++) { rowMap[p++] = y; for (int k = 0; k < addR[y] && p < H3; k++) rowMap[p++] = y; }
    while (p < H3) rowMap[p++] = H-1;

    Bitmap outb = new Bitmap(W3, H3, PixelFormat.Format32bppArgb);
    BitmapData od = outb.LockBits(new Rectangle(0,0,W3,H3), ImageLockMode.WriteOnly, PixelFormat.Format32bppArgb);
    int ost = od.Stride; byte[] op = new byte[ost*H3];
    for (int j = 0; j < H3; j++) {
      int sy = rowMap[j];
      for (int i = 0; i < W3; i++) {
        int sx = colMap[i], a = sy*st + sx*4, b3 = j*ost + i*4;
        op[b3] = px[a]; op[b3+1] = px[a+1]; op[b3+2] = px[a+2]; op[b3+3] = 255;
      }
    }
    System.Runtime.InteropServices.Marshal.Copy(op, 0, od.Scan0, op.Length);
    outb.UnlockBits(od); outb.Save(outp, ImageFormat.Png);

    Grab(outb); int[] r2 = Rect(); outb.Dispose(); sc.Dispose();
    int now = r2[1]-r2[0], noh = r2[3]-r2[2];
    int nb = Math.Max(Math.Max(r2[0]-r2[4], r2[5]-r2[1]), Math.Max(r2[2]-r2[6], r2[7]-r2[3]));
    return "Bild " + W3 + "x" + H3 + "  Oeffnung " + now + "x" + noh
         + "  Ratio " + Math.Round((double)now/noh, 4)
         + "  Rand " + nb + " px = " + Math.Round((double)nb/now*100, 2) + "%";
  }
}
