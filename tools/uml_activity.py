"""Primitif diagram aktivitas UML (matplotlib) untuk gambar Bab III.

Satuan koordinat adalah sentimeter pada ukuran cetak, sumbu y naik ke atas,
sehingga ukuran huruf di bawah sama dengan ukuran huruf pada halaman.

Notasi yang dipakai:
  * simpul awal  : lingkaran hitam;      simpul akhir : lingkaran bercincin;
  * aksi         : kotak bersudut tumpul; objek data  : kotak bersudut tajam;
  * keputusan    : belah ketupat;         fork/join   : palang hitam;
  * terima peristiwa (accept event): segi lima cekung di sisi kiri;
  * catatan      : kotak berlipat sudut, dihubungkan garis putus-putus;
  * lajur (swimlane) mendatar dengan kolom nama di kiri.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import (Circle, FancyArrowPatch, FancyBboxPatch,
                                Polygon, Rectangle)

plt.rcParams["font.family"] = "Times New Roman"
plt.rcParams["svg.fonttype"] = "none"

FS, FS_E = 7.5, 7.0       # pt: isi simpul, label panah
LW = 0.7
DASH = (0, (4, 3))
LS = 1.15                 # jarak baris


class Diagram:
    def __init__(self, width, y0, y1):
        self.W, self.Y0, self.Y1 = width, y0, y1
        self.fig = plt.figure(figsize=(width / 2.54, (y1 - y0) / 2.54))
        self.ax = ax = self.fig.add_axes([0, 0, 1, 1])
        ax.set_xlim(0, width)
        ax.set_ylim(y0, y1)
        ax.axis("off")
        self.fig.canvas.draw()
        self.R = self.fig.canvas.get_renderer()
        self.inv = ax.transData.inverted()
        self.nodes = {}

    # --- ukuran teks -------------------------------------------------------
    def text_size(self, t, fs=FS):
        tmp = self.ax.text(0, 0, t, fontsize=fs, linespacing=LS)
        bb = tmp.get_window_extent(renderer=self.R)
        tmp.remove()
        (x0, y0), (x1, y1) = self.inv.transform([(bb.x0, bb.y0), (bb.x1, bb.y1)])
        return x1 - x0, y1 - y0

    def _text(self, x, y, t, fs=FS, **kw):
        self.ax.text(x, y, t, ha=kw.pop("ha", "center"), va="center", fontsize=fs,
                     zorder=kw.pop("zorder", 4), linespacing=LS, **kw)

    # --- lajur ---------------------------------------------------------------
    def lanes(self, x0, x1, label_w, rows):
        """rows: daftar (y_bawah, y_atas, nama) dari atas ke bawah."""
        for yb, yt, name in rows:
            self.ax.add_patch(Rectangle((x0, yb), x1 - x0, yt - yb, lw=LW,
                                        ec="black", fc="white", zorder=0))
            self.ax.add_patch(Rectangle((x0, yb), label_w, yt - yb, lw=LW,
                                        ec="black", fc="#efefef", zorder=0.5))
            self._text(x0 + label_w / 2, (yb + yt) / 2, name)

    # --- simpul ----------------------------------------------------------
    def _box(self, key, x, y, text, w, rounded):
        tw, th = self.text_size(text)
        w, h = (w or tw + 0.3), th + 0.24
        style = "round,pad=0,rounding_size=0.12" if rounded else "square,pad=0"
        self.ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle=style,
                                         lw=LW, ec="black", fc="white", zorder=3))
        self._text(x, y, text)
        self.nodes[key] = (x, y, w, h)

    def action(self, key, x, y, text, w=None):
        self._box(key, x, y, text, w, rounded=True)

    def obj(self, key, x, y, text, w=None):
        self._box(key, x, y, text, w, rounded=False)

    def initial(self, key, x, y, r=0.13):
        self.ax.add_patch(Circle((x, y), r, fc="black", ec="black", lw=LW, zorder=3))
        self.nodes[key] = (x, y, 2 * r, 2 * r)

    def final(self, key, x, y, r=0.15):
        self.ax.add_patch(Circle((x, y), r, fc="white", ec="black", lw=LW, zorder=3))
        self.ax.add_patch(Circle((x, y), r * 0.6, fc="black", ec="black", lw=0, zorder=4))
        self.nodes[key] = (x, y, 2 * r, 2 * r)

    def decision(self, key, x, y, s=0.2):
        self.ax.add_patch(Polygon([(x - s, y), (x, y + s), (x + s, y), (x, y - s)],
                                  closed=True, fc="white", ec="black", lw=LW, zorder=3))
        self.nodes[key] = (x, y, 2 * s, 2 * s)

    def bar(self, key, x, y, length, vertical=True, t=0.09):
        w, h = (t, length) if vertical else (length, t)
        self.ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, fc="black",
                                    ec="black", lw=0, zorder=3))
        self.nodes[key] = (x, y, w, h)

    def accept(self, key, x, y, text, w=None, notch=0.22):
        """Aksi terima peristiwa: segi lima dengan takik ke dalam di sisi kiri."""
        tw, th = self.text_size(text)
        w, h = (w or tw + 0.3 + notch), th + 0.24
        x0, x1, y0, y1 = x - w / 2, x + w / 2, y - h / 2, y + h / 2
        self.ax.add_patch(Polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0 + notch, y)],
                                  closed=True, fc="white", ec="black", lw=LW, zorder=3))
        self._text(x + notch / 2, y, text)
        self.nodes[key] = (x, y, w, h)

    def note(self, key, x, y, text, w=None, fold=0.18):
        tw, th = self.text_size(text)
        w, h = (w or tw + 0.3), th + 0.24
        x0, x1, y0, y1 = x - w / 2, x + w / 2, y - h / 2, y + h / 2
        self.ax.add_patch(Polygon([(x0, y0), (x1, y0), (x1, y1 - fold), (x1 - fold, y1), (x0, y1)],
                                  closed=True, fc="white", ec="black", lw=LW, zorder=3))
        self.ax.plot([x1 - fold, x1 - fold, x1], [y1, y1 - fold, y1 - fold],
                     color="black", lw=LW, zorder=3.5)
        self._text(x, y, text, ha="center")
        self.nodes[key] = (x, y, w, h)

    # --- titik dan garis -----------------------------------------------------
    def P(self, key, side, d=0.0):
        """Titik pada sisi simpul; d menggeser sepanjang sisi itu."""
        x, y, w, h = self.nodes[key]
        return {"t": (x + d, y + h / 2), "b": (x + d, y - h / 2),
                "l": (x - w / 2, y + d), "r": (x + w / 2, y + d)}[side]

    def arrow(self, *points, dashed=False, head=True):
        pts = list(points)
        ls = DASH if dashed else "-"
        if len(pts) > 2:
            xs, ys = zip(*pts[:-1])
            self.ax.plot(xs, ys, color="black", lw=LW, linestyle=ls, zorder=2,
                         solid_capstyle="butt")
        if head:
            self.ax.add_patch(FancyArrowPatch(pts[-2], pts[-1], arrowstyle="-|>",
                                              mutation_scale=6, lw=LW, color="black",
                                              linestyle=ls, zorder=2, shrinkA=0, shrinkB=0))
        else:
            xs, ys = zip(*pts[-2:])
            self.ax.plot(xs, ys, color="black", lw=LW, linestyle=ls, zorder=2)

    def label(self, x, y, text, ha="center", bg=True):
        kw = dict(bbox=dict(fc="white", ec="none", pad=0.6)) if bg else {}
        self.ax.text(x, y, text, ha=ha, va="center", fontsize=FS_E, zorder=5,
                     linespacing=1.1, **kw)

    def save(self, out):
        out = Path(out)
        self.fig.savefig(out, dpi=400, facecolor="white")
        self.fig.savefig(out.with_suffix(".svg"), facecolor="white")
        print("saved", out, out.with_suffix(".svg"))
