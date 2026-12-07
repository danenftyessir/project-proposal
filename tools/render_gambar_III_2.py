"""Render Gambar III.2 (diagram aktivitas capstone dan modul penelitian ini).

Menggantikan diagram blok lama (masukan bimbingan 30 November 2026): satu sudut
pandang (alur aktivitas), lajur per bagian capstone tanpa nama anggota, simpul
awal yang jelas, M0 sebagai aksi terima peristiwa, dan label tanpa detail
implementasi. M3 dan M4 tidak digambar karena keduanya dipakai untuk evaluasi,
bukan alur pemeriksaan sistem (dijelaskan pada teks III.2 dan subbab IV.1).

Pemakaian:
    python tools/render_gambar_III_2.py bab3/gambar/gambar-III-2.png
"""
import sys

from uml_activity import Diagram

W = 14.6
d = Diagram(W, 0.2, 5.52)

X0, LBL = 0.05, 2.3
d.lanes(X0, W - 0.05, LBL, [
    (4.2, 5.45, "Tenaga kesehatan"),
    (3.2, 4.2, "Claim Review &\nResolution\nEngineering"),
    (2.2, 3.2, "Health Data &\nCross-Episode\nReconciliation"),
    (0.25, 2.2, "AI/NLP Semantic\nClaim Intelligence\n(penelitian ini)"),
])
Y1, Y2, Y3, Y4 = 4.72, 3.7, 2.7, 1.225
Y4a, Y4b = 1.69, 0.76

# --- Tenaga kesehatan --------------------------------------------------------
d.initial("S", 2.6, Y1)
d.action("A1", 4.6, Y1, "Mencatat atau memperbaiki\nCPPT dan resume medis")
d.action("A2", 9.9, Y1, "Meninjau rekomendasi\ntindak lanjut")
d.decision("D", 11.85, Y1)
d.final("E", 13.9, Y1)

# --- Claim Review -----------------------------------------------------------
d.action("R2", 9.9, Y2, "Menyusun rekomendasi\ntindak lanjut")
d.action("R1", 13.05, Y2, "Merekonsiliasi dan\nmenilai temuan")

# --- Health Data -------------------------------------------------------------
d.action("H1", 4.6, Y3, "Menyimpan versi dokumen\ndan catatan perubahan")

# --- Analisis semantik (penelitian ini) --------------------------------------
d.accept("M0", 4.6, Y4, "M0 Dokumen baru atau\nberubah, atau pemeriksaan\npenuh diminta")
d.action("M1", 7.95, Y4, "M1 Memecah dokumen\nmenjadi proposisi")
d.bar("F", 9.55, Y4, Y4a - Y4b + 0.5)
d.action("M2a", 11.3, Y4a, "M2a Memeriksa dengan\naturan (tanpa LLM)")
d.action("M2b", 11.3, Y4b, "M2b Membentuk\ntemuan dengan RAG", w=d.nodes["M2a"][2])
d.bar("J", 12.98, Y4, Y4a - Y4b + 0.5)
d.obj("TM", 13.9, Y4, "Temuan\nmentah", w=1.1)

# --- alur ------------------------------------------------------------------
d.arrow(d.P("S", "r"), d.P("A1", "l"))
d.arrow(d.P("A1", "b"), d.P("H1", "t"))
d.arrow(d.P("H1", "b"), d.P("M0", "t"))
d.arrow(d.P("M0", "r"), d.P("M1", "l"))
d.arrow(d.P("M1", "r"), d.P("F", "l"))
for m, y in (("M2a", Y4a), ("M2b", Y4b)):
    d.arrow((d.P("F", "r")[0], y), d.P(m, "l"))
    d.arrow(d.P(m, "r"), (d.P("J", "l")[0], y))
d.arrow(d.P("J", "r"), d.P("TM", "l"))
d.arrow(d.P("TM", "t"), (13.9, d.P("R1", "b")[1]))

# Versi dan catatan perubahan langsung ke Claim Review
xh = 12.3
d.arrow(d.P("H1", "r"), (xh, Y3), (xh, d.P("R1", "b")[1]))
d.label(9.0, Y3, "versi dan catatan perubahan")

d.arrow(d.P("R1", "l"), d.P("R2", "r"))
d.arrow(d.P("R2", "t"), d.P("A2", "b"))
d.arrow(d.P("A2", "r"), d.P("D", "l"))
d.arrow(d.P("D", "r"), d.P("E", "l"))
d.label(12.85, Y1 - 0.25, "[siap diajukan]", ha="center", bg=False)

# Putaran perbaikan: kembali ke pencatatan
ylp = 5.33
d.arrow(d.P("D", "t"), (11.85, ylp), (5.4, ylp), (5.4, d.P("A1", "t")[1]))
d.label(8.6, ylp, "[perlu perbaikan]")

d.save(sys.argv[1])
