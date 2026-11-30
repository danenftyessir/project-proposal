# Bab III — Analisis Masalah dan Rancangan Solusi

> **Status:** `SIAP DITINJAU`. Berkas ini memuat subbab III.1 dan III.2 versi padat (batas 3 halaman, diukur pada render Microsoft Word) dan mengacu pada Bab I resmi yang memuat dua pertanyaan penelitian (`modular/TA1 bab 1.docx`). Revisi 27 November 2026 menyesuaikan batas antarbidang dengan usulan anggota tim *Claim Review* (pemicu pemeriksaan M0, temuan mentah, *evidence locator*, definisi temuan yang sama, putaran perbaikan pada Gambar III.1); rinciannya ada di `bab3/Laporan_Audit_Revisi_Bab_III.md`. Versi lengkap sebelum pemadatan ada di `bab3/arsip/Bab_III_Draft_lengkap.md`. Gambar III.1 dirender dari `tools/render_gambar_III_1.py` ke `bab3/gambar/gambar-III-1.png`; blok Mermaid di bawah adalah sumber diagram yang setara. Daftar pustaka: `bab2/Daftar_Pustaka.md`.

---

## Naskah

## BAB III ANALISIS MASALAH DAN RANCANGAN SOLUSI

## III.1 Analisis Masalah

Resume medis menjadi sumber data pengodean klaim, tetapi ketentuan verifikasi klaim dan pengkajian rekam medis pada subbab I.1 dan II.1 tidak menyebut pemeriksaan kesesuaian isinya dengan catatan perkembangan pasien terintegrasi (CPPT). Di rumah sakit ibu dan anak (RSIA) yang menjadi mitra capstone, pemeriksaan kesiapan dokumen klaim masih manual menurut keterangan pimpinan, sedangkan unit, tahap, dan penanggung jawabnya belum dikonfirmasi. Kondisi yang diharapkan adalah ketidaksesuaian CPPT dan resume medis dalam satu episode rawat inap atau rawat jalan teridentifikasi sebelum pengajuan klaim sebagai temuan berisi kategori, alasan, rujukan, dan lokasi bukti. Temuan menjadi bahan peninjauan, bukan keputusan klinis atau pengodean otomatis (subbab I.4).

Dietrich dan Stubbert (2026, hlm. 96–98, 100) memeriksa kesalahan sisipan dalam satu catatan pemulangan dan menyebut konsistensi lintas dokumen sebagai arah lanjutan, sedangkan Zeba dkk. (2026, hlm. 1–4, 15) memeriksa ringkasan buatan model bahasa besar (LLM) dengan putusan biner yang tidak membedakan jenis ketidaksesuaian. Data keduanya berbahasa Inggris. Ijadi Maghsoodi dkk. (2026, hlm. 1, 9) menilai rancangan hibrida paling kredibel pada tugas yang terikat aturan, sensitif terhadap audit, dan bergantung pada alur kerja, tetapi menyebut basis empirisnya terbatas. Di antara sumber pada subbab II.1–II.4 dan ketiga karya itu, belum ada yang menguji kesesuaian CPPT terhadap resume medis pada teks klinis berbahasa Indonesia ataupun membandingkan pemeriksaan *rule-based*, AI/NLP berbasis *retrieval-augmented generation* (RAG), dan kombinasinya pada data dan label acuan yang sama.

## III.2 Gambaran Umum Solusi

Solusi yang diusulkan adalah sistem analisis semantik dengan enam modul untuk membentuk temuan ketidaksesuaian antara CPPT dan resume medis dalam satu episode. M0 menjalankan pemeriksaan saat ada versi baru atau permintaan; M1 memecah kedua dokumen menjadi proposisi yang mewarisi pengenal entri, isian, dan posisi asalnya; M2a membentuk temuan dengan aturan tanpa LLM, sedangkan M2b dengan RAG. Pada evaluasi atas satu versi dokumen per episode, M3 menyatukan (*union*) lalu mendeduplikasi temuan keduanya, dan M4 mengukur ketiga konfigurasi.

### III.2.1 Alternatif Solusi dan Pemilihannya

Tabel III.1. Keputusan rancangan teknis, alternatif, dan pilihan sementara

| Keputusan rancangan | Alternatif | Pilihan sementara, alasan, dan *trade-off* |
| --- | --- | --- |
| Pemicu pemeriksaan (M0) | Semua pemeriksaan tiap entri; sekali per episode; bertingkat | Bertingkat: *rule-based* tiap entri disimpan; AI/NLP pada bagian terdampak (entri atau isian yang berubah terhadap seluruh dokumen pasangannya) saat resume medis dibuat atau diubah atau atas permintaan pengguna, serta penuh sekali sebelum episode ditandai siap diajukan. AI/NLP tiap entri mahal dan memunculkan temuan berulang; pemeriksaan sekali per episode menunda temuan. |
| Satuan pembanding (M1) | Dokumen utuh; bagian SOAP; proposisi atomik | Proposisi atomik. Dokumen utuh tidak menunjuk entri bukti; bagian SOAP dapat memuat beberapa pernyataan. Proposisi dinilai satu per satu (Zeba dkk., 2026, hlm. 2, 4), tetapi segmentasi dapat keliru. |
| Pembentukan temuan (M2a, M2b) | LLM tanpa *retrieval*; RAG; RAG dengan graf pengetahuan | RAG atas proposisi kedua dokumen. *Retrieval* dapat diamati dan rujukan asli cepat ditemukan (Gao, Xiong, dkk., 2023, hlm. 14). RAG tidak menghilangkan halusinasi, dan perbandingannya dengan LLM tanpa *retrieval* di luar lingkup (subbab I.4). Graf pengetahuan memerlukan pengetahuan pakar (Murali dkk., 2023, hlm. 1). |
| Penggabungan temuan (M3) | *Union*; irisan (*intersection*); pemungutan suara berbobot (*weighted voting*) | *Union* dengan deduplikasi. Irisan membuang temuan yang hanya dihasilkan satu komponen; pemungutan suara berbobot memerlukan kalibrasi pada data berlabel. *Recall* tidak lebih rendah daripada komponen terbaik selama deduplikasi tidak menggabungkan dua temuan berbeda, tetapi *precision* dapat turun. |

### III.2.2 Modul, Diagram Blok Capstone, dan Kontrak Antarblok

Gambar III.1 menaruh keenam modul di antara bagian *Health Data & Cross-Episode Reconciliation* (data dan versi dokumen) dan *Claim Review & Resolution Engineering* (rekonsiliasi dan tindak lanjut temuan). Bagian *Claim Review* menerima temuan mentah M2a dan M2b, bukan keluaran M3, karena rekonsiliasi antarpemeriksaan dan antarversi dikerjakan di sana (subbab I.4). Karena M1 dipakai bersama, konfigurasi *rule-based* ikut memakai LLM saat segmentasi, sehingga pertanyaan penelitian 1 membandingkan konfigurasi pada proposisi yang sama, bukan sistem tanpa dan dengan LLM ataupun tiap teknik. M2a dibangun penulis (subbab I.5).

Kontrak masukan adalah entri CPPT dan resume medis terdeidentifikasi berpengenal pasien, episode, dokumen, entri, revisi, dan isian; cap waktu pengajuan klaim; serta kode kelompok ibu–bayi terverifikasi. Kontrak keluaran adalah penanda selesai (ID pemeriksaan, versi dokumen, dan jumlah temuan, boleh nol) dan temuan mentah yang disimpan tanpa diubah di layanan *Health Data*: ID temuan dan pemeriksaan, waktu dibuat, versi aturan atau model, kategori, kriteria taksonomi, objek informasi, aturan atau rujukan, alasan, komponen asal, dan *evidence locator* per lokasi bukti (pengenal, peran, serta posisi dan kutipan persis bila isian tidak kosong). Dalam satu pemeriksaan, dua temuan sama bila kategori, kriteria taksonomi, dan objek informasi sama serta lokasi buktinya beririsan pada isian dan revisi yang sama.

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

Tabel III.2 merinci pembangunan pemeriksaan (subbab I.5) pada data pengembangan. Kakasnya Python, pustaka NLP, *embedding*, penyimpanan vektor, dan statistik, serta sistem kendali versi. Sebelum langkah 2, LLM lokal atau *cloud* dipilih menurut izin RSIA mitra capstone, risiko identifikasi ulang (subbab II.5.3), dan biaya.

Tabel III.2. Langkah pengembangan dan keluarannya

| Langkah | Aktivitas teknis | Keluaran |
| --- | --- | --- |
| 1. Definisi dan kontrak | Menyepakati format versi, perubahan, pengenal, dan konvensi posisi (dengan bagian *Health Data*) serta isi temuan mentah dan kriteria kesamaan temuan (dengan bagian *Claim Review*); menetapkan definisi operasional kategori, termasuk *omission*, sebelum pelabelan | Kontrak antarblok dan definisi kategori |
| 2. Modul M1 | Menyusun pengurai entri, pemilihan versi, aturan pemecahan kalimat, dan *prompt* pemecah proposisi yang mewarisi pengenal dan posisi | Proposisi berpengenal |
| 3. Modul M2a dan M2b | Menyusun aturan M2a serta *retrieval* dan *prompt* M2b dengan kutipan bukti wajib; perbaikan dinilai informal oleh penulis (rentan bias, angka tidak dilaporkan) | Temuan mentah |
| 4. Modul M0, M3, dan M4 | Membangun pengatur pemicu, penggabung, dan perangkat evaluasi; menguji integrasi dengan peristiwa versi dan temuan ganda buatan | M0, M3, dan M4 teruji |
| 5. Pembekuan | Membekukan konfigurasi M1–M4 sebelum data uji dipakai (subbab IV.1) | Catatan konfigurasi berversi |
