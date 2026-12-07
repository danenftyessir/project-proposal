# Laporan Audit dan Revisi Bab III

Tanggal: 16 November 2026. Dikerjakan oleh sesi biasa (bukan agent a01–a13). `memory/**` tidak diubah.

**STATUS (7 Desember 2026): `DRAF` · `MENUNGGU KONFIRMASI PEMBIMBING`** setelah penerapan penyempitan cakupan (bagian terakhir laporan ini). Status awal 16 November: **SIAP DITINJAU.** Bab III memenuhi batas 3 halaman dan seluruh butir isi yang diminta. Atas persetujuan pengguna, Bab I Markdown dan Bab IV kemudian diselaraskan ke dua pertanyaan penelitian (butir 6). Keputusan tim dan pembimbing pada butir 7 masih terbuka.

## 1. Ringkasan revisi

- Isi Bab III turun dari sekitar 5,4 halaman menjadi 3 halaman pada render Microsoft Word.
- Semua rujukan pertanyaan penelitian diselaraskan ke dua pertanyaan pada Bab I resmi (`modular/TA1 bab 1.docx`).
- III.2.1 menjadi tabel empat keputusan rancangan teknis; sepuluh langkah menjadi lima langkah dalam tabel aktivitas dan keluaran.
- Diagram blok digambar ulang secara mendatar dan memuat nama anggota tiap bagian.
- Daftar pustaka docx kini hanya memuat lima sumber yang dikutip (sebelumnya 18, padahal 6 yang dikutip).

## 2. Perubahan struktur dan substansi

| Bagian | Perubahan |
| --- | --- |
| III.1 | Dua paragraf: kondisi saat ini dan kondisi yang diharapkan; celah penelitian. |
| III.2 | Satu paragraf pernyataan solusi dan status sementara seluruh pilihan. |
| III.2.1 | Tabel III.1 (keputusan, alternatif, pilihan sementara beserta alasan dan *trade-off*); kolom pertama menyebut modul yang menangani tiap keputusan. |
| III.2.2 | Modul, Gambar III.1, batas tanggung jawab, dan kontrak antarblok. |
| III.2.3 | Langkah pengembangan (Tabel III.2) dan kakas. Sebelumnya bernomor III.2.4. |

Keputusan pengguna yang tetap termuat: D-122 (M1 dipakai bersama dan memakai LLM), D-123 (leksikon dan pola di M2a), D-124 (pemeriksaan informal penulis, bias dinyatakan), D-125, D-126 (Ijadi Maghsoodi dkk.), D-127 (perbandingan RAG dengan LLM tanpa *retrieval* tidak dijawab). D-128 (daftar sepuluh langkah) digantikan arahan lima kelompok langkah.

## 3. Bagian yang dipangkas atau digabung

| Yang dipangkas atau digabung | Alasan |
| --- | --- |
| Subbab Kontrak Antarblok digabung ke III.2.2 | Menghemat satu heading dan membuat teks mengisi halaman 2 sebelum gambar; tanpa ini isi bab menjadi 3,1 halaman. |
| Kalimat regulasi beserta sitasi Kemenkes 2021 dan 2024 | Sudah diuraikan pada subbab I.1 dan II.1; diganti rujukan silang. |
| Kalimat tangkapan layar SIMRS dan data klaim *pending* Mei 2026 | Pengulangan Bab I; data *pending* tidak dipakai sama sekali sehingga tidak ada simpulan sebab-akibat. |
| Uraian tiap modul dalam paragraf | Dipindah ke Gambar III.1 dan Tabel III.2. |
| Paragraf alternatif (satuan, RAG, *union*, pengukuran) | Dipindah ke Tabel III.1. |
| Alternatif model NLI, nama korpus MIMIC, nama keempat kategori | Tidak diwajibkan arahan; kategori sudah didefinisikan pada subbab I.1. |
| Kepanjangan AI/NLP, LLM, SIMRS, SOAP, API | Sudah ada pada Bab I/II; lihat butir 7. |

## 4. Verifikasi jumlah halaman

| Perender | Isi Bab III | Catatan |
| --- | --- | --- |
| Microsoft Word (COM, ekspor PDF) | 3 halaman | Halaman 3 berakhir pada Tabel III.2; sisa ruang sekitar 1,5 cm. Halaman 1 dan 2 masing-masing menyisakan 0,6–1,4 cm. |
| LibreOffice | 3 halaman | Tidak dipakai sebagai acuan: badan teks dirender spasi tunggal, bukan 1,5. |

Temuan pengukuran: ukuran "3 halaman" pada versi sebelumnya berasal dari LibreOffice. Versi itu sekitar 3,5 halaman di LibreOffice dan lebih panjang lagi di Word. Ukuran huruf, margin, dan spasi tidak diubah. Ruang cadangan tipis; penambahan dua baris pada halaman mana pun dapat mendorong baris terakhir Tabel III.2 ke halaman 4.

## 5. Diagram dan pembagian tanggung jawab

Kesembilan unsur yang diminta ada pada Gambar III.1: SIMRS, bagian *Health Data & Cross-Episode Reconciliation* (Muhammad Raihaan Perdana), M1, M2a dan M2b yang terpisah, M3, M4 untuk ketiga konfigurasi, bagian *Claim Review & Resolution Engineering* (M. Abizzar Gamadrian), masukan dari luar sistem, dan hasil evaluasi untuk pertanyaan penelitian 1 dan 2.

M2a diberi tanda bintang: dibangun penulis menurut subbab I.5, tetapi pemiliknya dalam pembagian bidang tim belum ditetapkan. Dasarnya: `Penyelarasan Pemahaman Capstone.md` (baris 55 dan 169) menyebut aturan *rule-based* disusun Danen, sedangkan butir Q-B3-e di `memory/OPEN_QUESTIONS.md` masih terbuka. Rekomendasi: bila pengguna menegaskan dokumen penyelarasan itu final, tanda bintang dan penanda dihapus.

## 6. Konsistensi Bab I–IV

Sesuai di dalam Bab III: hanya pertanyaan penelitian 1 yang disebut di teks; diagram menyebut 1 dan 2; tidak ada "persoalan turunan" atau "1–3"; empat keputusan teknis tidak disebut pertanyaan penelitian.

Ditangani setelah persetujuan pengguna ("Ya, selaraskan", 16 November 2026):

1. `bab1/Bab_I_Draft.md` disinkronkan dengan `modular/TA1 bab 1.docx`: dua pertanyaan penelitian, paragraf komponen pemeriksaan menggantikan empat persoalan turunan, tujuan khusus ke-6 dihapus, pengantar ukuran keberhasilan dan langkah 4–5 I.5 mengikuti docx. Perbandingan baris demi baris menunjukkan tidak ada sisa perbedaan teks. Docx Bab I tidak diubah. Ini menggeser D-119 (Markdown sebagai sumber kebenaran) karena isi Markdown kini mengikuti docx; perlu dicatat di `memory/`.
2. `bab4/Bab_IV_Draft.md` disesuaikan seperti tabel berikut, dan `modular/TA1 bab 4.docx` dibangun ulang (nomor halaman dari render Word). Daftar pembekuan pada gerbang minggu 13 juga ditambah model *embedding* dan aturan pemecahan kalimat M1 agar sama dengan langkah 5 Bab III.

| Lokasi Bab IV | Sebelum | Sesudah |
| --- | --- | --- |
| T1 | subbab III.2.3 (kontrak); langkah 2, 3, dan awal langkah 1 subbab III.2.4 | subbab III.2.2; langkah 1 subbab III.2.3 |
| T2 | sisa langkah 1 dan langkah 4 | langkah 2 |
| T3 | langkah 5–7 | langkah 3 |
| T4 | langkah 8 dan 9 | langkah 4 |
| Gerbang minggu 13 | subbab III.2.4 | langkah 5 subbab III.2.3 |
| T6 | menjawab pertanyaan penelitian 1 dan 2 | pertanyaan penelitian 1 |
| T7 dan R2 | pertanyaan penelitian 3; "ketiga pertanyaan"; "1 dan 3" | pertanyaan penelitian 2; "kedua pertanyaan"; "1 dan 2" |

3. Konsistensi dengan proposal dua anggota lain: BELUM DAPAT DIVERIFIKASI (Bab III mereka tidak tersedia di repository).

## 7. Keputusan yang masih menunggu

| No. | Butir | Pihak |
| --- | --- | --- |
| 1 | Pemilik M2a (Q-B3-e) | Tim |
| 2 | Skema temuan dan kontrak antarblok (butir terbuka 1 dokumen penyelarasan) | Tim |
| 3 | Kebijakan LLM *cloud* atau lokal untuk teks klinis terdeidentifikasi | Pembimbing, RSIA mitra |
| 4 | Format ekspor CPPT dan resume medis dari SIMRS | RSIA mitra |
| 5 | Persetujuan penggabungan Kontrak Antarblok ke III.2.2 | Pengguna |
| 6 | T6 Bab IV masih menabulasikan hasil per kategori dan per komponen asal, padahal pertanyaan analisis per kategori sudah tidak ada di Bab I; dipertahankan sebagai bahan pembahasan atau dihapus | Pengguna |
| 7 | "Sistem" atau "komponen" analisis semantik (Q-B3-q); judul proposal memakai "komponen" | Pengguna |
| 8 | SIMRS dan SOAP belum ada di Daftar Singkatan; kepanjangan AI/NLP dan LLM tidak diulang di Bab III | Pengguna |
| 9 | Pencatatan revisi ini di `memory/**` (teks penanda berubah, D-128 digantikan, temuan perender) | Pengguna |

Teks penanda dipendekkan: "pemilik komponen *rule-based*" menjadi "pemilik M2a"; "skema temuan dan kontrak antarblok" menjadi "kontrak antarblok"; "format ekspor CPPT dan resume dari SIMRS" menjadi "format ekspor SIMRS"; "kebijakan LLM cloud vs model lokal untuk teks klinis terdeidentifikasi" menjadi "kebijakan LLM".

## 8. Berkas keluaran

- `modular/TA1 bab 3.docx` — naskah Bab III (menimpa versi commit c0df307).
- `modular/TA1 bab 3.pdf` — hasil ekspor Word, dipakai untuk menghitung halaman.
- `bab1/Bab_I_Draft.md` — disinkronkan dengan docx Bab I (dua pertanyaan penelitian).
- `bab4/Bab_IV_Draft.md` dan `modular/TA1 bab 4.docx` — rujukan langkah, subbab, dan pertanyaan penelitian diselaraskan.
- `bab3/Bab_III_Draft.md` — sumber Markdown, sinkron dengan docx.
- `bab3/gambar/gambar-III-1.png` dan `.svg` — diagram final.
- `tools/render_gambar_III_1.py` dan blok Mermaid di Markdown — sumber diagram yang dapat disunting.
- `tools/build_bab34_docx.py` — ditambah `--figure-width`, `--renderer word`, daftar pustaka Bab III, lebar tabel, dan pemisah halaman sebelum daftar pustaka.

Perintah bangun ulang:

```bash
python tools/render_gambar_III_1.py bab3/gambar/gambar-III-1.png
```

```bash
python tools/build_bab34_docx.py 3 --figure bab3/gambar/gambar-III-1.png --figure-width 14.0 --renderer word
```

## 9. Pengujian dan validasi

| Pemeriksaan | Hasil |
| --- | --- |
| Jumlah halaman isi (Word) | 3 |
| Seluruh baris Markdown ada di docx | Ya |
| Heading docx | III.1, III.2, III.2.1, III.2.2, III.2.3 |
| Sitasi dan daftar pustaka | 5 sumber dikutip, 5 entri, cocok dua arah |
| Rujukan silang | Gambar III.1, Tabel III.1, Tabel III.2, subbab I.1, I.3, I.4, I.5, II.1, II.1–II.4; semuanya ada |
| Daftar isi, gambar, tabel | Sesuai; nomor halaman dari render Word |
| `scripts/lint_prose.py` | MEDIUM 0, LOW 0, INFO 0 |
| Penanda | 4 (dua tim, satu pembimbing, satu data) |
| Tabel dan diagram | Diperiksa pada gambar halaman hasil Word; terbaca, huruf diagram 7–7,5 pt |

Batas pemeriksaan: nomor halaman sitasi diambil dari versi lengkap yang sudah diaudit sebelumnya dan tidak dibuka ulang ke PDF sumber pada sesi ini. Audit bahasa dilakukan dengan linter dan pembacaan sendiri, tanpa audit a09.

## Pembaruan: penghapusan penanda Bab III (18 November 2026)

Keempat penanda dihapus berdasarkan jawaban pengguna:

| Penanda | Dasar | Rumusan baru |
| --- | --- | --- |
| Pemilik M2a | Pengguna: M2a milik penulis | "M2a dibangun penulis sebagai bagian *AI/NLP Semantic Claim Intelligence* (subbab I.5)."; tanda bintang dan catatan pada Gambar III.1 dihapus |
| Kontrak antarblok | Pengguna: sudah disepakati | "Kedua kontrak ini disepakati bersama dua bagian capstone lainnya." |
| Kebijakan LLM | Pengguna: belum ada kebijakan | Kriteria pemilihan (izin RSIA mitra, risiko identifikasi ulang, biaya) ditetapkan sebelum langkah 2 |
| Format ekspor SIMRS | `Penyelarasan Pemahaman Capstone.md` tidak menyebut format; penerimaan dokumen adalah tugas bagian *Health Data*; OCR di luar lingkup | Langkah 1: format teks berkas masukan ditetapkan bersama bagian *Health Data* sesuai kontrak masukan |

Catatan yang perlu ditinjau:
- `Penyelarasan Pemahaman Capstone.md` butir terbuka 1 masih mencatat persetujuan skema temuan sebagai "Belum dibahas", sedangkan pengguna menyatakan kontrak sudah disepakati. Dokumen penyelarasan perlu diperbarui agar tidak bertentangan.
- Pada 182 PDF berkas klaim di `RSIA-source`, kepala dokumen CPPT tidak terdeteksi; CPPT hanya tersedia sebagai foto contoh. Sumber teks CPPT untuk data penelitian perlu dipastikan bersama bagian *Health Data* dan RSIA mitra.

Bab III tetap 3 halaman (TA1 bab 3 hlm. 12–14; gabungan hlm. 43–45).

## Pembaruan: definisi modul M1–M4 (18 November 2026)

- Pembuka III.2 kini mendefinisikan kelima modul secara eksplisit: "Sistem terdiri atas lima modul. M1 memecah kedua dokumen menjadi proposisi yang menyimpan posisi kalimat asalnya. M2a membentuk temuan dengan aturan tanpa LLM, sedangkan M2b membentuk temuan dengan RAG. M3 menyatukan temuan keduanya secara *union* lalu mendeduplikasinya, dan M4 mengukur ketiga konfigurasi terhadap label acuan."
- Di III.2.2, "modul itu" diganti menjadi "kelima modul tersebut".
- Agar tetap 3 halaman tanpa mengubah huruf, margin, atau spasi:
  - Kalimat "Seluruh pilihan pada Tabel III.1 masih sementara dan belum diuji" dihapus karena sudah dinyatakan judul dan kepala kolom Tabel III.1.
  - Baris RAG pada Tabel III.1 dipadatkan.
  - Langkah 3 Tabel III.2 dipadatkan; batasan bahwa pemeriksaan informal rentan bias dan angkanya tidak dilaporkan tetap dipertahankan.
  - Langkah 5 kini merujuk ke daftar pembekuan di subbab IV.1. Dengan demikian, rekomendasi lintas bab tentang kesamaan daftar pembekuan Bab III dan IV ikut terselesaikan.
- Bab III tetap 3 halaman: TA1 bab 3 hlm. 12–14; gabungan hlm. 43–45.

## Pembaruan: ruang cadangan tata letak (18 November 2026)

Di VS Code Office Viewer, Bab III meluap ke halaman berikutnya karena ruang tersisa di halaman terakhir pada render Word kurang dari satu baris (±21 pt). Untuk memberi cadangan sekitar empat baris (±80 pt) tanpa mengubah huruf, margin, atau spasi:
- Pengantar III.2.3 dipadatkan; isinya tetap: kakas, waktu pemilihan LLM, dan ketiga kriteria.
- Paragraf modul dan paragraf III.2.2 dirapatkan untuk menghapus baris yatim. Rujukan "M2a juga dibangun penulis (subbab I.5)" dipertahankan, sedangkan posisi M2a di bagian AI/NLP tetap terlihat pada Gambar III.1.
- Langkah 1 Tabel III.2 kini berbunyi "format teks berkas masukan bersama bagian *Health Data*".

Hasil render Word: TA1 bab 3 hlm. 12–14; gabungan hlm. 41–43. Penampil selain Word dapat menata halaman sedikit berbeda; acuan akhirnya PDF hasil ekspor Word.

## Pembaruan: pengenalan bagian capstone di III.2.2 (18 November 2026)

- Masalah: nama *Claim Review & Resolution Engineering* muncul dengan rujukan "(subbab I.4)". Padahal I.4 adalah Batasan Masalah dan tidak menyebut nama bagian; ketiga bagian capstone tidak pernah diperkenalkan di teks.
- Perbaikan (atas pilihan pengguna, hanya di III.2.2): kalimat pertama III.2.2 kini menyebut *Health Data & Cross-Episode Reconciliation* (penyiapan data per episode) dan *Claim Review & Resolution Engineering* (rekonsiliasi dan tindak lanjut). Rujukan subbab I.4 kini hanya dipakai untuk batas lingkup: "Rekonsiliasi temuan sesudah M3 berada di luar evaluasi penelitian ini (subbab I.4)."
- Agar cadangan sekitar empat baris tetap ada, beberapa frasa di III.2.2 dan baris M4 pada Tabel III.1 dipadatkan tanpa mengubah klaim.

## Pembaruan: penyelarasan batas antarbidang dari handoff anggota tim (27 November 2026)

Rincian lengkap (pemetaan butir handoff, perubahan pendukung, konflik, dan batas pemeriksaan) ada di `bab1/Catatan_Revisi_Handoff_Bab_III.md`. Ringkasan khusus Bab III:

- Modul baru M0 (pengatur pemicu) dan baris "Pemicu pemeriksaan (M0)" pada Tabel III.1. Baris "Pengukuran (M4)" dihapus karena isinya sudah ada di I.4 dan I.5.
- M3 dan M4 dinyatakan sebagai konfigurasi evaluasi pada satu versi dokumen per episode. Bagian *Claim Review* menerima temuan mentah M2a dan M2b, bukan keluaran M3.
- Kontrak masukan per entri dengan pengenal pasien tersamar, episode, dokumen, versi, dan entri. Kontrak keluaran berupa temuan mentah dengan ID temuan, komponen asal, dan *evidence locator* per lokasi bukti. Definisi temuan yang sama dipakai bersama bagian *Claim Review*.
- Gambar III.1 digambar ulang. Tambahannya: simulasi pencatatan prototipe sebagai sumber versi, panah versi baru dan catatan perubahan ke bagian *Claim Review*, putaran tindak lanjut → tenaga kesehatan memperbaiki dokumen → versi baru → pemeriksaan ulang, permintaan pemeriksaan penuh, dan simpul temuan mentah.
- Istilah "resume medis atau padanannya", cakupan rawat inap atau rawat jalan, dan penyebutan "RSIA yang menjadi mitra capstone".
- Huruf tabel Bab III diubah menjadi 9 pt agar sama dengan tabel Bab IV; lebar kolom disesuaikan.
- Hasil render Word: TA1 bab 3 hlm. 12–14; gabungan hlm. 41–43. Sisa ruang di halaman terakhir sekitar 28 pt (sebelumnya sekitar 80 pt).

## Pembaruan: tanggapan Raihaan (27 November 2026)

Rincian ada di `bab1/Catatan_Revisi_Handoff_Bab_III.md` bagian E. Perubahan di Bab III:

- Kontrak masukan memuat pengenal entri, revisi, dan isian.
- *Evidence locator* menunjuk posisi kutipan dalam isian; isian kosong ditunjuk tanpa kutipan.
- Temuan mentah "disimpan tanpa diubah".
- Definisi temuan yang sama dibatasi "dalam satu pemeriksaan".
- Unsur "konteks kejadian" dikeluarkan dari isi temuan mentah.
- Pada Gambar III.1, simpul sumber versi menjadi "Simulasi pencatatan prototipe (awal: data SIMRS terdeidentifikasi)" dan M1 mewarisi pengenal entri dan isian.

Hasil render Word: Bab III tetap 3 halaman (TA1 bab 3 hlm. 12–14; gabungan hlm. 41–43), dengan sisa ruang di halaman terakhir sekitar 39 pt.

## Pembaruan: tanggapan kedua Raihaan (29 November 2026)

Rincian ada di `bab1/Catatan_Revisi_Handoff_Bab_III.md` bagian G. Perubahan: panah ke-7 Gambar III.1 menjadi "perbaikan dokumen"; kontrak masukan memuat kode kelompok ibu–bayi terverifikasi; kontrak keluaran memuat penanda selesai pemeriksaan per versi dokumen (juga bila tanpa temuan) dan menyebut penyimpanan temuan mentah di layanan *Health Data*; Tabel III.2 langkah 1 memuat konvensi posisi. Render Word: TA1 bab 3 hlm. 12–14, sisa sekitar 19 pt; gabungan hlm. 41–43.

## Pembaruan: tanggapan Abizzar (30 November 2026)

Rincian ada di `bab1/Catatan_Revisi_Handoff_Bab_III.md` bagian H. Definisi temuan yang sama memakai kriteria taksonomi dan lokasi bukti beririsan pada isian dan revisi yang sama; kontrak keluaran memuat isi penanda selesai serta ID pemeriksaan, waktu dibuat, versi aturan atau model, kriteria taksonomi, dan peran lokasi bukti; "resume medis atau padanannya" menjadi "resume medis". Lebar Gambar III.1 menjadi 14,0 cm (perintah build: `--figure-width 14.0`). Render Word: hlm. 12–14, sisa sekitar 7 pt.

## Pembaruan: tindak lanjut bimbingan 30 November 2026 (1 Desember 2026)

Sumber masukan: transkrip bimbingan TA daring 30 November 2026 (Pak Satrio dan Bu Latifa). Masukan yang ditujukan kepada Danendra ada pada 0:13:50–0:21:42 dan 0:42:05–0:58:07; komentar diagram kepada Raihaan (0:31:33–0:39:00) dan Abizzar (1:06:43–1:14:53) dinyatakan berlaku sama. Versi sebelum revisi ini disimpan di `bab3/arsip/Bab_III_Draft_sebelum_bimbingan_30Nov.md`, diagram blok lama di `bab3/arsip/gambar-III-1_diagram_blok_lama.png`.

### Perubahan dan dasarnya

| Butir | Perubahan | Dasar (stempel waktu transkrip) |
| --- | --- | --- |
| Gambar masalah | Gambar III.1 baru: diagram aktivitas berlajur (tenaga kesehatan dan DPJP; rumah sakit; verifikator BPJS Kesehatan) yang menunjukkan alur dokumen rawat inap menuju klaim dan catatan titik masalah. Isi tiap aktivitas dicek ke Permenkes 26/2021 hlm. 8–9 (tugas dokter, koder, verifikator) dan ke klaim Bab I yang sudah berhalaman. Alur klaim tertunda dinyatakan disederhanakan karena tidak ada pada halaman regulasi tersebut. | Pak Satrio 0:31:33, 0:50:42, 1:09–1:11; Bu Latifa 0:40:15 |
| Gambar berbasis regulasi | Gambar III.1 mengambil peran Gambar II.1 (alur yang disusun penulis dari regulasi), yang menurut pembimbing termasuk analisis, bukan studi literatur. Gambar II.1 di Bab II belum dihapus (lihat isu terbuka). | Pak Satrio 1:12:41–1:14:02 |
| Definisi "tidak sesuai" | III.1 kini menyebut empat kategori subbab I.1 dan pengecualian perbedaan karena perkembangan klinis (bunyi kepastian mengikuti Bab I: "dapat dijelaskan … tidak otomatis"). | Bu Latifa 0:14:46 |
| Persoalan rancangan | Daftar P1–P4 dipindah dari III.1 ke Tabel III.1 (III.2.1) karena merupakan persoalan solusi, bukan masalah. P1 lama (pemicu per entri/per episode/bertingkat) dihapus karena pilihan implementasi; P2–P4 lama menjadi P1–P3. Tabel menjadi tiga kolom (Persoalan; Alternatif dan pilihan awal; Alasan dan batas). | Pak Satrio 0:52:27–0:54:28, 1:07:51–1:09 |
| Abstraksi M0 | M0 diuraikan secara fungsional: memulai pemeriksaan saat ada dokumen baru atau berubah, atau saat pemeriksaan penuh diminta; cara mengenali perubahan ditetapkan saat implementasi. | Pak Satrio 0:51:31–0:54:28 |
| Diagram solusi | Diagram blok diganti Gambar III.2: diagram aktivitas UML dengan satu sudut pandang, lajur per bagian capstone tanpa nama anggota, simpul awal dan akhir, M0 sebagai aksi terima peristiwa, fork/join untuk M2a dan M2b, objek data "temuan mentah", dan putaran perbaikan. Label detail implementasi (pengenal, *evidence locator*, "satu versi per episode") dihapus. M3 dan M4 tidak digambar karena hanya dipakai untuk evaluasi; teks III.2 menyatakannya. | Pak Satrio 0:36:31–0:39:00, 0:47:41, 0:50:42; Bu Latifa 0:54:31 |
| Penjelasan gambar | III.2.2 menjelaskan notasi yang tidak baku (segi lima bertakik, kotak bersudut tajam), alur, dan penanggung jawab bagian; gambar dirujuk dari teks. | Pak Satrio 1:14:53 |
| Kontrak antarbagian | Diringkas menjadi masukan dan keluaran inti; kriteria temuan ganda merujuk subbab I.5 (sudah memuat definisi yang sama). | Pak Satrio 1:07:51–1:09, 1:22:50 |
| III.2.3 | Dihapus. Isinya sudah ada di subbab I.5 (tahapan, pembekuan konfigurasi) dan Bab IV (T1–T4, gerbang pembekuan, risiko R4 untuk LLM lokal/*cloud*). Pernyataan bias pemeriksaan informal penulis (D-124) dipertahankan sebagai satu klausa di III.2.2. | Bu Latifa 1:15:22–1:17:47; Pak Satrio 1:20–1:24 |

Rincian yang tidak lagi ada di naskah Bab III tetapi tetap tercatat: kode kelompok ibu–bayi terverifikasi dan cap waktu pengajuan klaim pada kontrak masukan; penanda selesai pemeriksaan, penyimpanan temuan mentah di layanan *Health Data*, ID temuan, versi aturan atau model, dan unsur *evidence locator* pada kontrak keluaran. Sumbernya: `bab1/Catatan_Revisi_Handoff_Bab_III.md` (bagian E–H) dan Tabel IV.1 (T1–T3).

### Perubahan pendukung

- Bab IV: rujukan "pemicu bertingkat (subbab III.2.1)", "langkah 1–4/5 subbab III.2.3", dan "subbab III.2.2" (daftar modul) diganti agar sesuai struktur Bab III yang baru. Tidak ada perubahan substansi jadwal atau risiko.
- `tools/build_bab34_docx.py`: mendukung baris gambar Markdown `![..](path){width=..}` sehingga satu bab dapat memuat beberapa gambar; Tabel III.1 tiga kolom; daftar pustaka Bab III menambah Kementerian Kesehatan (2021, 2022b, 2024) yang dikutip pada Gambar III.1.
- `tools/build_gabungan.py`: gambar Bab III dan IV disalin otomatis dari docx modular; argumen `--figure` dan `--figure4` tidak dipakai lagi.
- `tools/uml_activity.py` (baru), `tools/render_gambar_III_1.py` (kini gambar masalah), `tools/render_gambar_III_2.py` (baru, gambar solusi).

### Verifikasi

- Render Microsoft Word: Bab III 3 halaman (TA1 bab 3 hlm. 12–14; baris terakhir pada y = 750 pt dari batas sekitar 754 pt, sehingga cadangan hampir nol). Dokumen gabungan: Bab III hlm. 41–43, Bab IV mulai hlm. 44; kedua gambar Bab III tersalin pada hlm. 41 dan 43.
- PDF modular Bab IV tetap 18 halaman.

### Isu terbuka

1. Penyempitan objek informasi atau kategori berdasarkan penyebab klaim tertunda yang paling sering (Bu Latifa 0:17:19–0:21:42). Butuh data dari RSIA melalui Abizzar dan keputusan bersama pembimbing; berdampak pada Bab I (tujuan khusus 1, pertanyaan penelitian 1, I.4). Status: `MENUNGGU KONFIRMASI PEMBIMBING`. Diterapkan 7 Desember 2026; lihat bagian "Pembaruan: penerapan penyempitan cakupan".
2. Diagram aktivitas dan dokumen bersama capstone (Bu Latifa 0:54:31; Pak Satrio 0:56:13–0:57:34). Lajur bagian Raihaan dan Abizzar pada Gambar III.2 ditulis penulis dan belum dicocokkan dengan Bab III mereka. Status: `MENUNGGU KEPUTUSAN TIM`; konsistensi lintas proposal `BELUM DAPAT DIVERIFIKASI`.
3. ~~Gambar II.1 masih ada di Bab II.~~ Selesai 1 Desember 2026 atas persetujuan pengguna ("Ya, hapus"); lihat bagian berikut.
4. Alur internal RSIA (SIMRS, rekap bulanan, pengiriman ulang klaim tertunda) baru berupa keterangan lisan anggota tim pada bimbingan; belum dimasukkan ke naskah sampai dikonfirmasi.
5. Kebolehan lampiran pada TA1 untuk menampung rincian kontrak (Pak Satrio 1:14:05 juga belum yakin). Perlu dicek ke templat atau tim TA.

## Pembaruan: penghapusan Gambar II.1 dari Bab II (1 Desember 2026)

Dasar: Pak Satrio (1:12:41–1:14:02) menyatakan gambar alur yang disusun penulis dari regulasi adalah interpretasi penulis sehingga termasuk analisis (Bab III), bukan studi literatur. Perannya kini diambil Gambar III.1. Persetujuan pengguna: "Ya, hapus".

- Yang dihapus dari Bab II: kalimat pengantar "Keterkaitan dokumen … digambarkan pada Gambar II.1.", paragraf gambar, keterangan Gambar II.1, dan entri daftar gambarnya (docx modular). Isi subbab II.1.4 lainnya, termasuk Tabel II.1, tidak berubah.
- Penomoran ulang: Gambar II.2 → II.1 (struktur resume medis SATUSEHAT), II.3 → II.2 (struktur graf FHIR), II.4 → II.3 (alur dasar RAG), pada keterangan dan rujukan teks. Berkas gambar diganti nama dengan nomor yang sama; berkas Gambar II.1 lama diarsipkan di `bab2/gambar/arsip/`.
- Berkas yang diubah: `13523136-Proposal-IF4091-Capstone-Individu-2026-Draft-Bab1-Bab2.docx` dan PDF-nya, `modular/TA1 bab 2.docx` dan PDF-nya, `bab2/II.1_*.md`, `bab2/II.2_*.md`, `bab2/II.4_*.md`. Dokumen gabungan Bab 1–3 dan Bab 1–4 serta docx modular Bab III–IV (yang memakai `TA1 bab 2.docx` sebagai kerangka) dibangun ulang.
- Tidak diubah: `bab2/Bab_II_Revisi_Notulensi.md` (DRAFT 6, struktur subbabnya berbeda dari docx dan masih memuat Gambar II.1 versi Mermaid) dan `bab2/Bab_II_Migrasi.docx` (berkas migrasi lama). Keduanya bukan sumber docx resmi saat ini.
- Verifikasi PDF: tidak ada sisa teks Gambar II.1 lama; rujukan Gambar II.1–II.3 masing-masing 2 kali pada docx resmi Bab I–II (teks dan keterangan) dan 3 kali pada modular serta gabungan (ditambah daftar gambar); tidak ada lagi Gambar II.4. Nomor halaman daftar isi Bab I–II tidak berubah (Gambar II.1 lama hanya setinggi sekitar 1 cm). Gabungan: Bab III tetap hlm. 41–43, Bab IV mulai hlm. 44; TA1 bab 3 tetap 3 halaman.
- Temuan yang sudah ada sebelumnya dan tidak diubah: daftar gambar docx resmi Bab I–II masih berupa *placeholder* "<jika diperlukan>", dan daftar tabelnya memuat "Tabel II.1. Perbandingan karya terdahulu …" yang tidak ada di badan dokumen (dilaporkan `refresh_daftar.py`). Dokumen gabungan menyusun daftar gambar dan tabel sendiri sehingga tidak terdampak.

## Pembaruan: penerapan penyempitan cakupan (7 Desember 2026)

Dasar: `bab1/Usulan_Penyempitan_Cakupan.md` (Opsi A), yang disusun dari bimbingan 30 November 2026 dan data klaim *pending* Mei 2026 (agregat). Persetujuan pengguna: "Lakukan usulan", lalu jawaban atas empat pertanyaan pada sesi yang sama: definisi temuan yang sama ditulis per butir; M1 tetap berbasis LLM; judul individual dipertahankan; perubahan diterapkan sampai docx dan PDF. Sesi biasa (bukan agent a01–a13); `memory/**` tidak diubah.

### Keputusan yang diterapkan dan statusnya

| ID | Keputusan | Status |
| --- | --- | --- |
| D1 | Objek penelitian individual: dukungan CPPT terhadap setiap diagnosis dan tindakan pada resume medis, satu arah (resume medis ke CPPT) | Diterapkan atas persetujuan penulis; `MENUNGGU PEMBIMBING` |
| D2 | Pertanyaan penelitian 1 dan 2 hanya untuk rawat inap (termasuk IGD yang menjadi bagian episode rawat inap) | Diterapkan; `MENUNGGU PEMBIMBING`, dan tim perlu tahu karena rawat jalan termasuk lingkup capstone |
| D3 | Mekanisme *union* lalu deduplikasi dikeluarkan dari Bab I; tetap pilihan awal P3 di Tabel III.1 | Diterapkan; `MENUNGGU PEMBIMBING` |
| D4 | Aturan di luar pertanyaan penelitian 1 (Z37, rawat inap kurang dari 6 jam, ibu–bayi, ketepatan kode) | Tidak ditulis di naskah; `MENUNGGU ANGGOTA` |
| D5 | Dua temuan sama bila menunjuk butir diagnosis atau tindakan yang sama pada isian dan revisi resume medis yang sama (I.5 langkah 3) | Ditulis di naskah; `MENUNGGU ANGGOTA` (persetujuan Abizzar) |
| D6 | M1 tetap berbasis LLM; P1, kalimat validitas III.2.2, T2, dan R4 tidak diubah | `DIPUTUSKAN` sementara; dikaji ulang setelah contoh ekspor SIMRS diterima |
| D7 | Verifikasi alasan Z37 (kemungkinan lintas episode) | `MENUNGGU DATA`; naskah hanya memuat label alasan verifikator |
| Judul | Judul individual "Pengembangan dan Evaluasi Komponen Analisis Semantik untuk Pemeriksaan Konsistensi Dokumentasi Klinis dalam Mendukung Kesiapan Klaim BPJS" dipertahankan, meskipun lebih luas daripada isi | `TERBUKA`, dibahas dengan pembimbing |

Ambang *precision* (Bab I 0,80 dan lebih tinggi daripada setiap komponen; usulan awal `Penyelarasan` 0,70) tidak diubah dan tetap perlu disepakati bersama pembimbing.

### Perubahan naskah

- **Bab I** (`bab1/Bab_I_Draft.md`, `modular/TA1 bab 1.docx`, kerangka gabungan Bab1-Bab2): 24 penggantian kalimat melalui `tools/replace_paragraphs.py` dan penghapusan empat butir daftar kategori. Yang berubah: paragraf data *pending* dan paragraf kategori I.1, paragraf terakhir I.1, I.2 paragraf pertama dan kedua, pengantar pertanyaan penelitian, pertanyaan penelitian 1 dan 2, tujuan utama, tujuan khusus 1 dan 3, kalimat pelaporan terpisah di I.3, I.4 butir 1–4, 7, dan 9, serta I.5 langkah 2–5.
- **Bab III:** paragraf kedua dan ketiga III.1; Gambar III.1 (titik masalah baru dan catatan data agregat Mei 2026 yang ditambatkan pada aktivitas verifikasi; keterangan sumber gambar ditambah data klaim *pending*); kalimat M3 di III.2; Tabel III.1 menjadi empat persoalan dengan P4 (cakupan aturan *rule-based*); kontrak keluaran III.2.2 memuat butir yang dipersoalkan dan jenis ketidaksesuaian.
- **Bab IV:** T1 (definisi operasional dukungan CPPT serta daftar diagnosis dan tindakan untuk aturan), T3 (kriteria dukungan untuk daftar terpilih), T6 (pelaporan rawat inap dan rawat jalan terpisah dihapus; "di luar taksonomi" menjadi "di luar definisi ketidaksesuaian"), dan R5 ("draf definisi kategori" menjadi "draf definisi operasional dukungan CPPT").

### Perbedaan dari teks draf usulan

- I.2 paragraf kedua dan I.5 langkah 3: draf usulan menulis bahwa kedua komponen memeriksa "seluruh butir yang sama". Kalimat itu bertentangan dengan P4 (aturan *rule-based* hanya untuk daftar terpilih). Naskah memakai "Kedua komponen memeriksa diagnosis dan tindakan pada pasangan CPPT dan resume medis yang sama …" dan "… cakupan aturan *rule-based* dijelaskan pada subbab III.2.1".
- I.5 langkah 4: frasa "kombinasi *union*" yang terlewat di draf usulan juga diganti menjadi "kombinasi keduanya".
- Bab III dipadatkan agar tetap 3 halaman: kalimat pertama III.1 paragraf kedua diringkas (keterangan bahwa Gambar III.1 mengikuti regulasi dan menyederhanakan alur klaim tertunda tetap ada); kalimat "dasar yang dicatat dengan istilah lain atau pada waktu berbeda tetap dihitung sebagai dukungan" menggantikan kalimat definisi yang lebih panjang; uraian M0 tidak lagi menyebut cara mengenali perubahan (detail implementasi); sel P4 diringkas; penjelasan notasi UML (segi lima bertakik, kotak objek) di III.2.2 dihapus.
- R5 di Bab IV tidak disebut dalam draf usulan, tetapi memuat "definisi kategori" dan disesuaikan.

### Perubahan pendukung

- `tools/render_gambar_III_1.py`: teks catatan titik masalah dan catatan data baru.
- `tools/build_bab34_docx.py`: huruf Tabel III.1 kembali 9 pt (sama dengan tabel Bab IV, sesuai keputusan 16 November; versi 1 Desember memakai 12 pt tanpa catatan alasan) dengan lebar kolom 2000/2600/3725 dxa; baris tabel Bab III tidak lagi boleh terpotong halaman, sedangkan baris tabel Bab IV tetap boleh.

### Verifikasi

- Render Microsoft Word: Bab III 3 halaman (TA1 bab 3 hlm. 1–3 isi bab; baris terakhir pada y = 712 pt dari batas sekitar 754 pt, cadangan sekitar dua baris); Tabel III.1 terbagi di antara baris P3 dan P4 dengan kepala tabel diulang. Gabungan Bab 1–4: Bab III hlm. 41–43, Bab IV mulai hlm. 44 (53 halaman); gabungan Bab 1–3 49 halaman; PDF modular Bab I 21, Bab III 16, Bab IV 18 halaman; kerangka Bab1-Bab2 46 halaman.
- Pencarian teks PDF (keenam berkas): tidak ada lagi "empat kategori", "keempat kategori", *Omission*, *Contextual/temporal*, "union lalu", "putusan biner", "rawat jalan secara terpisah", "taksonomi", "setiap jenis perawatan", atau "definisi kategori". Penomoran daftar Bab I (tujuan khusus 1–5, batasan 1–9, metodologi 1–5) tetap berurutan setelah empat butir kategori dihapus.
- `scripts/lint_prose.py`: Bab I, III, dan IV masing-masing MEDIUM 0 dan LOW 0; INFO pada pertanyaan penelitian 1 (62 kata).
- Belum diperiksa: konsistensi dengan proposal Raihaan dan Abizzar (`BELUM DAPAT DIVERIFIKASI`); Bab II tidak memakai istilah keempat kategori sehingga tidak diubah.
