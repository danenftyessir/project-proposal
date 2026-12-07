# Bab III — Analisis Masalah dan Rancangan Solusi

> **Status:** `DRAF` · `MENUNGGU KONFIRMASI PEMBIMBING`. Revisi 7 Desember 2026 menerapkan penyempitan cakupan (`bab1/Usulan_Penyempitan_Cakupan.md`): III.1 memakai data klaim *pending* Mei 2026 dan definisi dukungan CPPT terhadap diagnosis dan tindakan; Gambar III.1 diberi titik masalah baru dan catatan data agregat; M3 tidak lagi dikunci pada *union* di teks pembuka (*union* tetap pilihan awal P3); Tabel III.1 mendapat P4 (cakupan aturan *rule-based*); kontrak keluaran memuat butir yang dipersoalkan. M1 tetap berbasis LLM sampai contoh ekspor SIMRS diterima. Berkas ini memuat subbab III.1 dan III.2 versi padat (batas 3 halaman, diukur pada render Microsoft Word) dan mengacu pada Bab I resmi yang memuat dua pertanyaan penelitian (`modular/TA1 bab 1.docx`). Revisi 1 Desember 2026 menindaklanjuti bimbingan 30 November 2026: III.1 kini memuat gambar masalah (Gambar III.1, diagram aktivitas alur dokumen menuju klaim menurut regulasi beserta titik masalahnya) dan definisi kategori ketidaksesuaian; persoalan rancangan dipindah ke III.2.1; persoalan pemicu (P1 lama) dihapus karena merupakan pilihan implementasi; uraian M0 dan kontrak antarbagian diabstraksikan; diagram blok diganti diagram aktivitas berlajur (Gambar III.2). Rincian dan sumber tiap perubahan ada di `bab3/Laporan_Audit_Revisi_Bab_III.md`. Versi sebelum revisi ini: `bab3/arsip/Bab_III_Draft_sebelum_bimbingan_30Nov.md`; versi lengkap sebelum pemadatan: `bab3/arsip/Bab_III_Draft_lengkap.md`. Gambar dirender dari `tools/render_gambar_III_1.py` dan `tools/render_gambar_III_2.py` (primitif notasi di `tools/uml_activity.py`). Daftar pustaka: `bab2/Daftar_Pustaka.md`.
>
> **Keputusan terbuka:** (1) penyempitan cakupan telah diterapkan dan menunggu konfirmasi pembimbing; definisi temuan yang sama per butir menunggu persetujuan Abizzar; (2) diagram aktivitas bersama capstone dengan Raihaan dan Abizzar (masukan Bu Latifa). Gambar III.2 memuat lajur bagian anggota lain dan perlu dicocokkan dengan Bab III mereka.

---

## Naskah

## BAB III ANALISIS MASALAH DAN RANCANGAN SOLUSI

## III.1 Analisis Masalah

Gambar III.1 menunjukkan alur dokumen rawat inap menuju klaim menurut regulasi. Resume medis yang dibuat DPJP saat pasien pulang menjadi sumber pengodean, lalu verifikator BPJS Kesehatan memeriksa kelengkapan berkas klaim serta kesesuaian diagnosis dan tindakan pada resume medis dengan ICD-10 dan ICD-9-CM (Kementerian Kesehatan Republik Indonesia, 2021, hlm. 8–9). Ketentuan verifikasi klaim dan pengkajian rekam medis tidak menyebut pemeriksaan kesesuaian resume medis dengan catatan perkembangan pasien terintegrasi (CPPT) sebelum klaim diajukan, sedangkan pengkajian rekam medis dilakukan berkala atas sampel (subbab I.1 dan II.1).

![Gambar III.1](gambar/gambar-III-1.png){width=14.0}

Gambar III.1. Alur dokumen rawat inap menuju klaim menurut regulasi (diolah dari Kementerian Kesehatan Republik Indonesia, 2021, 2022b, 2024, dan data klaim *pending* Mei 2026)

Di rumah sakit ibu dan anak (RSIA) yang menjadi mitra capstone, pemeriksaan kesiapan klaim masih manual menurut pimpinan, tetapi unit dan tahapnya belum dikonfirmasi sehingga Gambar III.1 mengikuti regulasi dan menyederhanakan alur klaim tertunda. Pada Mei 2026, seluruh 18 klaim rawat inap yang tertunda di RSIA tersebut ditandai verifikator sebagai kode diagnosis atau prosedur yang tidak tepat; pada empat klaim, misalnya, verifikator meminta bukti pemberian cairan untuk diagnosis dehidrasi. Yang diharapkan adalah diagnosis dan tindakan pada resume medis yang tidak didukung CPPT dalam episode yang sama teridentifikasi sebelum pengodean; dasar yang dicatat dengan istilah lain atau pada waktu berbeda tetap dihitung sebagai dukungan (subbab I.1 dan I.2).

Dietrich dan Stubbert (2026, hlm. 96–98, 100) memeriksa satu catatan pemulangan, sedangkan Zeba dkk. (2026, hlm. 1–4, 15) menilai ringkasan buatan model bahasa besar (LLM); data keduanya berbahasa Inggris. Rancangan hibrida dinilai paling kredibel untuk tugas yang terikat aturan, tetapi basis empirisnya terbatas (Ijadi Maghsoodi dkk., 2026, hlm. 1, 9). Pembandingan pemeriksaan *rule-based*, AI/NLP berbasis *retrieval-augmented generation* (RAG), dan kombinasinya untuk memeriksa dukungan CPPT terhadap diagnosis dan tindakan pada resume medis berbahasa Indonesia belum ada (subbab II.1–II.4).

## III.2 Gambaran Umum Solusi

Solusinya adalah sistem analisis semantik dengan enam modul. M0 memulai pemeriksaan ketika dokumen dibuat atau berubah, atau ketika pemeriksaan penuh diminta sebelum klaim diajukan. M1 memecah kedua dokumen menjadi proposisi yang tetap menunjuk entri dan isian asalnya. M2a membentuk temuan dengan aturan tanpa LLM, sedangkan M2b membentuk temuan dengan RAG. Untuk evaluasi di luar alur pemeriksaan, M3 menggabungkan temuan keduanya per butir diagnosis atau tindakan pada satu versi dokumen per episode, dan M4 mengukur ketiga konfigurasi.

### III.2.1 Alternatif Solusi dan Pemilihannya

Tabel III.1 memuat empat persoalan rancangan beserta pilihan awalnya, yang dapat berubah setelah prototipe diuji.

Tabel III.1. Persoalan rancangan, alternatif solusi, dan pilihan awal

| Persoalan | Alternatif dan pilihan awal | Alasan dan batas |
| --- | --- | --- |
| P1. Bukti temuan perlu dapat ditunjuk sampai entri dan isian. | (a) dokumen utuh, (b) bagian SOAP, atau (c) proposisi atomik. Pilihan awal: (c) pada M1. | (a) tidak menunjuk entri bukti dan (b) memuat beberapa pernyataan. Proposisi dinilai satu per satu (Zeba dkk., 2026, hlm. 2, 4). Batas: segmentasi dapat keliru. |
| P2. Temuan AI/NLP perlu berdasar kedua dokumen dengan rujukan terlacak. | (a) LLM tanpa *retrieval*, (b) RAG, atau (c) RAG dengan graf pengetahuan. Pilihan awal: (b) atas proposisi pada M2b. | *Retrieval* dapat diamati dan rujukannya cepat ditemukan (Gao, Xiong, dkk., 2023, hlm. 14), sedangkan (c) perlu pengetahuan pakar (Murali dkk., 2023, hlm. 1). Batas: halusinasi tetap mungkin. |
| P3. Penggabungan tidak boleh membuang temuan satu komponen. | (a) *union*, (b) irisan, atau (c) pemungutan suara berbobot. Pilihan awal: (a) lalu deduplikasi pada M3. | (a) menjaga *recall* komponen terbaik bila deduplikasi tepat, (b) membuang temuan satu komponen, dan (c) perlu kalibrasi berlabel. Batas: *precision* dapat turun. |
| P4. Aturan *rule-based* memerlukan kriteria dukungan per diagnosis atau tindakan. | (a) semua diagnosis dan tindakan, (b) yang paling sering muncul pada data pengembangan, atau (c) yang ada pada data klaim *pending*. Pilihan awal: (b) pada M2a. | (a) perlu kriteria untuk setiap penyakit dan (c) terlalu sedikit untuk evaluasi; kriteria (b) disepakati tenaga ahli. Batas: butir di luar daftar hanya diperiksa M2b. |

### III.2.2 Alur Sistem dan Kontrak Antarbagian

Gambar III.2 adalah diagram aktivitas UML dengan satu lajur untuk tenaga kesehatan dan setiap bagian capstone. Setelah tenaga kesehatan mencatat atau memperbaiki dokumen, bagian *Health Data & Cross-Episode Reconciliation* (Muhammad Raihaan Perdana) menyimpan versinya dan M0–M2b membentuk temuan mentah. Bagian *Claim Review & Resolution Engineering* (M. Abizzar Gamadrian) merekonsiliasi temuan antarpemeriksaan dan antarversi, lalu menyusun rekomendasi tindak lanjut untuk ditinjau tenaga kesehatan.

![Gambar III.2](gambar/gambar-III-2.png){width=14.0}

Gambar III.2. Diagram aktivitas capstone dan modul penelitian ini

Masukan bagian penelitian ini adalah CPPT dan resume medis terdeidentifikasi per episode beserta pengenal entri, isian, dan revisinya. Keluarannya adalah temuan mentah berisi butir diagnosis atau tindakan yang dipersoalkan, jenis ketidaksesuaian, alasan, rujukan, komponen asal, dan lokasi bukti untuk ditinjau, bukan keputusan klinis atau pengodean otomatis (subbab I.4); kriteria temuan ganda mengikuti subbab I.5. M1 berbasis LLM dipakai bersama sehingga pertanyaan penelitian 1 membandingkan konfigurasi pada proposisi yang sama, bukan sistem tanpa dan dengan LLM. M2a dibangun penulis; perbaikan M2a dan M2b melalui pemeriksaan informal penulis rentan bias (subbab IV.1).
