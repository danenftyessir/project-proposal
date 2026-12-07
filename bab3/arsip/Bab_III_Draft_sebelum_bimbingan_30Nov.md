# Bab III — Analisis Masalah dan Rancangan Solusi

> **Status:** `SIAP DITINJAU`. Berkas ini memuat subbab III.1 dan III.2 versi padat (batas 3 halaman, diukur pada render Microsoft Word) dan mengacu pada Bab I resmi yang memuat dua pertanyaan penelitian (`modular/TA1 bab 1.docx`). Revisi 27 November 2026 menyesuaikan batas antarbidang dengan usulan anggota tim *Claim Review* (pemicu pemeriksaan M0, temuan mentah, *evidence locator*, definisi temuan yang sama, putaran perbaikan pada Gambar III.1); rinciannya ada di `bab3/Laporan_Audit_Revisi_Bab_III.md`. Revisi 30 November 2026 menyamakan ukuran huruf tabel dengan teks isi (12 pt), merinci persoalan rancangan P1–P4 pada III.1, menyusun Tabel III.1 per persoalan (Persoalan, Alternatif yang dipertimbangkan, Pilihan awal, Alasan dan batas), dan mengubah tabel langkah pengembangan menjadi paragraf agar tetap 3 halaman; Gambar III.1 dirender selebar 13 cm (`--figure-width 13.0`). Versi lengkap sebelum pemadatan ada di `bab3/arsip/Bab_III_Draft_lengkap.md`. Gambar III.1 dirender dari `tools/render_gambar_III_1.py` ke `bab3/gambar/gambar-III-1.png`; blok Mermaid di bawah adalah sumber diagram yang setara. Daftar pustaka: `bab2/Daftar_Pustaka.md`.

---

## Naskah

## BAB III ANALISIS MASALAH DAN RANCANGAN SOLUSI

## III.1 Analisis Masalah

Resume medis menjadi sumber pengodean klaim, tetapi ketentuan verifikasi klaim dan pengkajian rekam medis (subbab I.1 dan II.1) tidak menyebut pemeriksaan kesesuaiannya dengan catatan perkembangan pasien terintegrasi (CPPT). Di rumah sakit ibu dan anak (RSIA) yang menjadi mitra capstone, pemeriksaan kesiapan klaim masih manual menurut pimpinan, tetapi unit dan tahapnya belum dikonfirmasi. Yang diharapkan adalah ketidaksesuaian CPPT dan resume medis dalam satu episode teridentifikasi sebelum klaim diajukan sebagai temuan berisi kategori, alasan, rujukan, dan lokasi bukti, bukan keputusan klinis atau pengodean otomatis (subbab I.4).

Dietrich dan Stubbert (2026, hlm. 96–98, 100) memeriksa satu catatan pemulangan, sedangkan Zeba dkk. (2026, hlm. 1–4, 15) memberi putusan biner tanpa jenis ketidaksesuaian atas ringkasan buatan model bahasa besar (LLM). Data keduanya berbahasa Inggris. Rancangan hibrida dinilai paling kredibel untuk tugas yang terikat aturan, tetapi basis empirisnya terbatas (Ijadi Maghsoodi dkk., 2026, hlm. 1, 9). Pembandingan pemeriksaan *rule-based*, AI/NLP berbasis *retrieval-augmented generation* (RAG), dan kombinasinya pada CPPT dan resume medis berbahasa Indonesia belum ada (subbab II.1–II.4). Persoalannya sebagai berikut.

P1. Pemeriksaan perlu mengikuti perubahan dokumen tanpa AI/NLP tiap entri.
P2. Bukti temuan perlu dapat ditunjuk sampai entri dan isian.
P3. Temuan AI/NLP perlu berdasar kedua dokumen dan rujukannya terlacak.
P4. Penggabungan dua komponen tidak boleh membuang temuan satu komponen.

## III.2 Gambaran Umum Solusi

Solusinya adalah sistem analisis semantik dengan enam modul. M0 menjalankan *rule-based* setiap entri disimpan, AI/NLP pada entri atau isian yang berubah saat resume medis dibuat, diubah, atau diminta, serta AI/NLP penuh sebelum episode ditandai siap diajukan. M1 memecah kedua dokumen menjadi proposisi berpengenal entri, isian, dan posisi asal. M2a membentuk temuan dengan aturan tanpa LLM dan M2b dengan RAG. Pada satu versi dokumen per episode, M3 menyatukan (*union*) lalu mendeduplikasi temuan keduanya, dan M4 mengukur ketiga konfigurasi.

### III.2.1 Alternatif Solusi dan Pemilihannya

Tabel III.1. Alternatif solusi per persoalan dan pilihan awal

| Persoalan | Alternatif yang dipertimbangkan | Pilihan awal | Alasan dan batas |
| --- | --- | --- | --- |
| P1 | (a) semua tiap entri, (b) sekali per episode, atau (c) bertingkat | (c) bertingkat (M0) | (a) mahal dan memunculkan temuan berulang, sedangkan (b) menunda temuan. Batas: perubahan CPPT di luar pemicu menunggu pemicu berikutnya. |
| P2 | (a) dokumen utuh, (b) bagian SOAP, atau (c) proposisi atomik | (c) proposisi atomik (M1) | (a) tidak menunjuk entri bukti dan (b) memuat beberapa pernyataan. Proposisi dinilai satu per satu (Zeba dkk., 2026, hlm. 2, 4). Batas: segmentasi dapat keliru. |
| P3 | (a) LLM tanpa *retrieval*, (b) RAG, atau (c) RAG dengan graf pengetahuan | (b) RAG atas proposisi (M2b) | *Retrieval* dapat diamati dan rujukannya cepat ditemukan (Gao, Xiong, dkk., 2023, hlm. 14), sedangkan (c) perlu pengetahuan pakar (Murali dkk., 2023, hlm. 1). Batas: halusinasi tetap mungkin. |
| P4 | (a) *union*, (b) irisan, atau (c) pemungutan suara berbobot | (a) *union* lalu deduplikasi (M3) | (a) menjaga *recall* komponen terbaik bila deduplikasi tepat, (b) membuang temuan satu komponen, dan (c) perlu kalibrasi berlabel. Batas: *precision* dapat turun. |

### III.2.2 Modul, Diagram Blok Capstone, dan Kontrak Antarblok

Gambar III.1 menaruh keenam modul di antara bagian *Health Data* (data dan versi dokumen) dan *Claim Review* (tindak lanjut temuan), yang menerima temuan mentah M2a dan M2b, bukan keluaran M3, karena rekonsiliasi antarpemeriksaan dan antarversi dikerjakan di sana. M1 yang memakai LLM dipakai bersama sehingga pertanyaan penelitian 1 membandingkan konfigurasi pada proposisi yang sama, bukan sistem tanpa dan dengan LLM. M2a dibangun penulis (subbab I.5).

Kontrak masukan adalah entri CPPT dan resume medis terdeidentifikasi berpengenal pasien, episode, dokumen, entri, revisi, dan isian, beserta cap waktu pengajuan klaim dan kode kelompok ibu–bayi terverifikasi. Kontrak keluaran adalah penanda selesai dan temuan mentah yang disimpan utuh di layanan *Health Data*, berisi ID, versi aturan atau model, kategori, kriteria taksonomi, objek informasi, rujukan, alasan, komponen asal, dan *evidence locator* (pengenal, posisi, dan kutipan persis). Dalam satu pemeriksaan, dua temuan sama bila kategori, kriteria taksonomi, dan objek informasi sama serta lokasi buktinya beririsan pada isian dan revisi yang sama.

```mermaid
flowchart TB
  SRC["Simulasi pencatatan prototipe<br/>(awal: data SIMRS terdeidentifikasi)"]
  DOC["Tenaga kesehatan<br/>memperbaiki dokumen"]
  subgraph HD["Health Data & Cross-Episode Reconciliation (Muhammad Raihaan Perdana)"]
    HD1["Versi tingkat entri<br/>dan catatan perubahan"]
  end
  subgraph AS["AI/NLP Semantic Claim Intelligence (Danendra Shafi Athallah): sistem analisis semantik (penelitian ini)"]
    M0["M0 Pengatur Pemicu"]
    M1["M1 Segmentasi (LLM; mewarisi pengenal entri dan isian)"]
    M2a["M2a Pemeriksa Rule-based<br/>(aturan eksplisit; tanpa LLM)"]
    M2b["M2b Pembentuk Temuan RAG<br/>(retrieval dan LLM)"]
    TM[/"Temuan mentah: ID, komponen asal,<br/>evidence locator"/]
    M3["M3 Union dan Deduplikasi<br/>(satu versi per episode)"]
    M4["M4 Perangkat Evaluasi<br/>(ketiga konfigurasi)"]
  end
  subgraph CR["Claim Review & Resolution Engineering (M. Abizzar Gamadrian)"]
    CR1["Rekonsiliasi antarpemeriksaan<br/>dan antarversi, penilaian,<br/>dan tindak lanjut"]
  end
  EXT["Dari luar sistem:<br/>label acuan tenaga ahli dan<br/>skor penilaian kejelasan"]
  OUT["Hasil evaluasi untuk<br/>pertanyaan penelitian 1 dan 2"]
  SRC -- "entri disimpan" --> HD1
  HD1 -- "peristiwa versi baru dan dokumen per entri" --> M0
  HD1 -- "versi baru dan catatan perubahan" --> CR1
  M0 -- "pemicu" --> M1
  M1 -- "proposisi dan pengenal" --> M2a
  M1 -- "proposisi dan pengenal" --> M2b
  M2a --> TM
  M2b --> TM
  TM -- "temuan mentah" --> CR1
  CR1 -- "permintaan pemeriksaan penuh sebelum diajukan" --> M0
  CR1 -- "tindak lanjut" --> DOC
  DOC -- "perbaikan dokumen" --> SRC
  TM --> M3
  TM -. "temuan tiap komponen" .-> M4
  M3 -- "temuan kombinasi" --> M4
  EXT --> M4
  M4 --> OUT
```

Gambar III.1. Diagram blok capstone dan penanggung jawab tiap bagian

### III.2.3 Langkah Pengembangan dan Kakas

Pembangunan pada data pengembangan (subbab I.5) dimulai dari kontrak antarbagian dan definisi kategori, termasuk *omission*, sebelum pelabelan. Berikutnya disusun M1, lalu aturan M2a serta *retrieval* dan *prompt* M2b dengan kutipan bukti wajib. Perbaikannya dinilai informal oleh penulis sehingga rentan bias. Setelah M0, M3, dan M4 dibangun dan diuji integrasinya, konfigurasi M1–M4 dibekukan sebelum data uji dipakai (subbab IV.1). Kakasnya Python, pustaka NLP, *embedding*, penyimpanan vektor, statistik, dan kendali versi. LLM lokal atau *cloud* dipilih menurut izin RSIA mitra capstone, risiko identifikasi ulang (subbab II.5.3), dan biaya.
