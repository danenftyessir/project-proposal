"""Render Gambar III.1 (diagram aktivitas alur dokumen rawat inap menuju klaim).

Gambar masalah untuk subbab III.1: alur menurut regulasi (Permenkes 24/2022,
Permenkes 26/2021 hlm. 8-9, KMK 1596/2024) dan titik yang belum diperiksa.
Sejak 7 Desember 2026 (penyempitan cakupan), titik masalah dirumuskan sebagai
dukungan CPPT terhadap diagnosis dan tindakan pada resume medis, dan catatan
agregat data klaim pending Mei 2026 ditambatkan pada aktivitas verifikasi.
Alur klaim tertunda (pending) disederhanakan; prosedur internal RSIA mitra
capstone belum dikonfirmasi. Gambar ini menggantikan Gambar II.1 lama (alur
yang disusun penulis dari regulasi), yang dihapus dari Bab II pada 1 Desember
2026 atas masukan bimbingan 30 November 2026; berkasnya diarsipkan di
bab2/gambar/arsip/.

Pemakaian:
    python tools/render_gambar_III_1.py bab3/gambar/gambar-III-1.png
"""
import sys

from uml_activity import Diagram

W = 14.6
d = Diagram(W, 0.12, 3.82)

# Lajur dari atas ke bawah: (y_bawah, y_atas, nama)
X0, LBL = 0.05, 2.3
d.lanes(X0, W - 0.05, LBL, [
    (2.5, 3.75, "Tenaga kesehatan\ndan DPJP"),
    (1.43, 2.5, "Rumah sakit:\npengodean dan\npengajuan klaim"),
    (0.17, 1.43, "Verifikator\nBPJS Kesehatan"),
])
Y1, Y2, Y3 = 3.125, 1.965, 0.86

# --- Tenaga kesehatan dan DPJP ---------------------------------------------
d.initial("S", 2.65, Y1)
d.action("A1", 4.2, Y1, "Mengisi CPPT dan\nmemverifikasinya\nsetiap hari", w=2.4)
d.action("A2", 7.1, Y1, "Membuat resume\nmedis saat\npasien pulang", w=2.4)
d.note("NT", 11.6, Y1,
       "Titik masalah: tidak ada langkah yang\n"
       "memeriksa dukungan CPPT terhadap diagnosis\n"
       "dan tindakan pada resume medis")

# --- Rumah sakit -----------------------------------------------------------
d.action("B1", 7.1, Y2, "Mengodekan diagnosis dan\ntindakan dari resume medis", w=3.4)
d.action("B2", 10.0, Y2, "Mengajukan\nklaim", w=1.8)
d.action("B3", 12.95, Y2, "Melengkapi atau\nmemperbaiki berkas", w=2.6)

# --- Verifikator BPJS Kesehatan ----------------------------------------------
d.action("C1", 10.0, Y3, "Memverifikasi kelengkapan\nberkas dan kesesuaian kode", w=3.5)
d.decision("D", 12.95, Y3)
d.final("E", 14.2, Y3)
# Data klaim pending (agregat) ditambatkan pada aktivitas verifikasi
NP_TXT = ("Mei 2026: 18 klaim rawat inap tertunda\n"
          "karena kode diagnosis atau prosedur\n"
          "dinilai tidak tepat")
NP_W = d.text_size(NP_TXT)[0] + 0.5
d.note("NP", LBL + 0.25 + NP_W / 2, Y3, NP_TXT, w=NP_W)
d.arrow(d.P("NP", "r"), d.P("C1", "l"), dashed=True, head=False)

# --- alur ------------------------------------------------------------------
d.arrow(d.P("S", "r"), d.P("A1", "l"))
d.arrow(d.P("A1", "r"), d.P("A2", "l"))
d.arrow(d.P("A2", "b"), d.P("B1", "t"))
d.arrow(d.P("B1", "r"), d.P("B2", "l"))
d.arrow(d.P("B2", "b"), d.P("C1", "t"))
d.arrow(d.P("C1", "r"), d.P("D", "l"))
d.arrow(d.P("D", "r"), d.P("E", "l"))
d.label(13.58, Y3 - 0.33, "[lengkap\ndan sesuai]", bg=False)
d.arrow(d.P("D", "t"), d.P("B3", "b"))
d.label(12.85, (d.P("D", "t")[1] + d.P("B3", "b")[1]) / 2, "[tertunda]", ha="right")
d.arrow(d.P("B3", "l"), d.P("B2", "r"))

# Catatan ditambatkan pada peralihan resume medis -> pengodean
yk = d.P("B1", "t")[1] + 0.055
xn = d.P("NT", "b", -1.6)
d.arrow(xn, (xn[0], yk), (7.1, yk), dashed=True, head=False)

d.save(sys.argv[1])
