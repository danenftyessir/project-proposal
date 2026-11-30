"""Render Gambar III.1 (diagram blok capstone) untuk Bab III.

Sumber yang dapat disunting: berkas ini dan blok Mermaid pada
`bab3/Bab_III_Draft.md`. Keduanya harus memuat node, panah, dan label yang
sama; berkas ini hanya menambah tata letak.

Satuan koordinat adalah sentimeter pada ukuran cetak (lebar 14,6 cm),
sehingga ukuran huruf di bawah adalah ukuran huruf pada halaman.

Pemakaian:
    python tools/render_gambar_III_1.py bab3/gambar/gambar-III-1.png
Berkas .svg dengan nama yang sama ikut ditulis (dapat disunting di Inkscape).
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

plt.rcParams["font.family"] = "Times New Roman"
plt.rcParams["svg.fonttype"] = "none"

W, Y0, Y1 = 14.6, 0.95, 8.68         # cm
FS, FS_E = 7.5, 7.0                 # pt: node/klaster, label panah
LW = 0.7
DASH = (0, (4, 3))

fig = plt.figure(figsize=(W / 2.54, (Y1 - Y0) / 2.54))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W)
ax.set_ylim(Y0, Y1)
ax.axis("off")
fig.canvas.draw()
R = fig.canvas.get_renderer()
inv = ax.transData.inverted()
nodes = {}


def text_size(t, fs, **kw):
    tmp = ax.text(0, 0, t, fontsize=fs, linespacing=1.15, **kw)
    bb = tmp.get_window_extent(renderer=R)
    tmp.remove()
    (x0, y0), (x1, y1) = inv.transform([(bb.x0, bb.y0), (bb.x1, bb.y1)])
    return x1 - x0, y1 - y0


def node(key, x, y, text, w=None):
    tw, th = text_size(text, FS)
    w, h = (w or tw + 0.3), th + 0.26
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                                boxstyle="round,pad=0,rounding_size=0.12",
                                lw=LW, ec="black", fc="white", zorder=3))
    ax.text(x, y, text, ha="center", va="center", fontsize=FS, zorder=4,
            linespacing=1.15)
    nodes[key] = (x, y, w, h)


def cluster(x0, y0, x1, y1, title, tx, ty):
    ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, y1 - y0,
                                boxstyle="round,pad=0,rounding_size=0.15",
                                lw=LW, ec="black", fc="#f2f2f2", zorder=1))
    ax.text(tx, ty, title, ha="center", va="center", fontsize=FS,
            zorder=4, linespacing=1.15)


def N(key, side, d=0.0):
    """Titik pada sisi node; d menggeser sepanjang sisi itu."""
    x, y, w, h = nodes[key]
    return {"t": (x + d, y + h / 2), "b": (x + d, y - h / 2),
            "l": (x - w / 2, y + d), "r": (x + w / 2, y + d)}[side]


def arrow(p, q, dashed=False):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=6,
                                 lw=LW, color="black", zorder=2,
                                 linestyle=DASH if dashed else "-",
                                 shrinkA=0, shrinkB=0))


def poly(points, dashed=False):
    xs, ys = zip(*points[:-1])
    ax.plot(xs, ys, color="black", lw=LW, linestyle=DASH if dashed else "-",
            zorder=2, solid_capstyle="butt")
    arrow(points[-2], points[-1], dashed=dashed)


def label(x, y, text, ha="center"):
    ax.text(x, y, text, ha=ha, va="center", fontsize=FS_E, zorder=5,
            linespacing=1.1, bbox=dict(fc="white", ec="none", pad=0.6))


# --- Baris atas: sumber versi dan putaran perbaikan -------------------------
node("SRC", 2.12, 8.2, "Simulasi pencatatan prototipe\n(awal: data SIMRS terdeidentifikasi)", w=4.1)
node("DOC", 13.0, 8.2, "Tenaga kesehatan\nmemperbaiki dokumen", w=2.9)

# --- Lajur kiri: bagian Health Data, hasil, dan masukan luar ----------------
cluster(0.05, 4.45, 3.45, 7.38,
        "Health Data & Cross-Episode\nReconciliation\n(Muhammad Raihaan Perdana)",
        tx=1.75, ty=5.08)
node("HD1", 1.75, 6.42, "Versi tingkat entri\ndan catatan perubahan", w=3.1)
node("OUT", 1.75, 3.2, "Hasil evaluasi untuk\npertanyaan penelitian\n1 dan 2", w=3.1)
node("EXT", 1.75, 1.6, "Dari luar sistem:\nlabel acuan tenaga ahli dan\nskor penilaian kejelasan", w=3.3)

# --- Lajur tengah: sistem analisis semantik (penelitian ini) ----------------
cluster(3.85, 1.0, 11.05, 7.38,
        "AI/NLP Semantic Claim Intelligence (Danendra Shafi Athallah):\n"
        "sistem analisis semantik (penelitian ini)",
        tx=7.45, ty=7.0)
node("M0", 7.45, 6.25, "M0 Pengatur Pemicu", w=2.35)
node("M1", 7.45, 5.35, "M1 Segmentasi (LLM; mewarisi pengenal entri dan isian)", w=6.3)
node("M2a", 5.62, 4.04, "M2a Pemeriksa Rule-based\n(aturan eksplisit; tanpa LLM)", w=3.4)
node("M2b", 9.25, 4.04, "M2b Pembentuk Temuan RAG\n(retrieval dan LLM)", w=3.5)
node("M4", 5.4, 1.57, "M4 Perangkat Evaluasi\n(ketiga konfigurasi)", w=2.7)
node("M3", 9.42, 1.57, "M3 Union dan Deduplikasi\n(satu versi per episode)", w=3.15)

# Temuan mentah: data, bukan modul (sudut tajam)
TMx, TMy, TMt = 7.45, 2.88, "Temuan mentah: ID, komponen asal,\nevidence locator"
tw, th = text_size(TMt, FS)
TMw, TMh = tw + 0.3, th + 0.26
ax.add_patch(FancyBboxPatch((TMx - TMw / 2, TMy - TMh / 2), TMw, TMh,
                            boxstyle="square,pad=0", lw=LW, ec="black", fc="white", zorder=3))
ax.text(TMx, TMy, TMt, ha="center", va="center", fontsize=FS, zorder=4, linespacing=1.15)
nodes["TM"] = (TMx, TMy, TMw, TMh)

# --- Lajur kanan: bagian Claim Review ---------------------------------------
cluster(11.45, 3.55, 14.55, 7.38,
        "Claim Review &\nResolution Engineering\n(M. Abizzar Gamadrian)",
        tx=13.0, ty=4.2)
node("CR1", 13.0, 6.0, "Rekonsiliasi\nantarpemeriksaan dan\nantarversi, penilaian,\ndan tindak lanjut", w=2.8)

# --- Panah: alur sistem berjalan --------------------------------------------
# Sumber -> versi tingkat entri
arrow((1.15, N("SRC", "b")[1]), (1.15, N("HD1", "t")[1]))
label(1.25, 7.6, "entri disimpan", ha="left")

# Versi baru dan catatan perubahan -> Claim Review (lewat atas)
ytop = 7.6
poly([(2.75, N("HD1", "t")[1]), (2.75, ytop), (12.35, ytop), (12.35, N("CR1", "t")[1])])
label(7.45, ytop, "versi baru dan catatan perubahan")

# Peristiwa versi baru -> M0
yev = N("M0", "l")[1]
arrow((N("HD1", "r")[0], yev), N("M0", "l"))
label(4.95, yev, "peristiwa versi\nbaru dan dokumen\nper entri")

# Claim Review -> M0 (permintaan pemeriksaan penuh)
arrow((N("CR1", "l")[0], yev), N("M0", "r"))
label(9.85, yev, "permintaan\npemeriksaan penuh\nsebelum diajukan")

# M0 -> M1
arrow(N("M0", "b"), N("M1", "t"))
label(7.6, (N("M0", "b")[1] + N("M1", "t")[1]) / 2, "pemicu", ha="left")

# M1 -> M2a, M2b
arrow((5.95, N("M1", "b")[1]), (5.95, N("M2a", "t")[1]))
arrow((8.95, N("M1", "b")[1]), (8.95, N("M2b", "t")[1]))
label(7.45, (N("M1", "b")[1] + N("M2a", "t")[1]) / 2, "proposisi dan\npengenal")

# M2a, M2b -> temuan mentah
arrow((6.6, N("M2a", "b")[1]), (6.6, N("TM", "t")[1]))
arrow((8.3, N("M2b", "b")[1]), (8.3, N("TM", "t")[1]))

# Temuan mentah -> Claim Review
xr = 11.25
ycr = N("CR1", "l", -0.45)[1]
poly([N("TM", "r"), (xr, TMy), (xr, ycr), N("CR1", "l", -0.45)])
label(10.25, TMy, "temuan\nmentah")

# Tindak lanjut -> tenaga kesehatan -> simulasi pencatatan
arrow((13.65, N("CR1", "t")[1]), (13.65, N("DOC", "b")[1]))
label(14.1, 7.6, "tindak\nlanjut")
arrow(N("DOC", "l"), N("SRC", "r"))
label(7.45, 8.2, "perbaikan dokumen")

# --- Panah: konfigurasi evaluasi pada satu versi per episode ----------------
arrow((8.6, N("TM", "b")[1]), (8.6, N("M3", "t")[1]))
arrow((6.3, N("TM", "b")[1]), (6.3, N("M4", "t")[1]), dashed=True)
label(6.2, (N("TM", "b")[1] + N("M4", "t")[1]) / 2, "temuan tiap komponen", ha="right")
arrow(N("M3", "l"), N("M4", "r"))
label((N("M3", "l")[0] + N("M4", "r")[0]) / 2, 1.57, "temuan\nkombinasi")

# Dari luar sistem -> M4 -> hasil evaluasi
arrow((N("EXT", "r")[0], 1.42), (N("M4", "l")[0], 1.42))
poly([(N("M4", "l")[0], 1.77), (3.65, 1.77), (3.65, 3.2), N("OUT", "r")])

out = Path(sys.argv[1])
fig.savefig(out, dpi=400, facecolor="white")
fig.savefig(out.with_suffix(".svg"), facecolor="white")
print("saved", out, out.with_suffix(".svg"))
