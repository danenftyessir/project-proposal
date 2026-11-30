# Catatan Revisi Bab I dan Bab III — Penyelarasan Batas Antarbidang (27 November 2026)

**Status:** `SIAP DITINJAU`. Butir pada bagian C memerlukan pembahasan tim. Atas permintaan pengguna (27 November 2026), pembahasan itu ditunda dan naskah tidak diubah untuk butir-butir tersebut.

**Dasar:** dua handoff anggota tim yang ditempelkan pengguna:

1. Abizzar (*Claim Review & Resolution Engineering*): usulan batas antarbidang Bab III, dalam dua pesan.
2. Raihaan (*Health Data & Cross-Episode Reconciliation*): tanggapan atas usulan Abizzar. Raihaan menyetujui arah pembagian dan menambahkan beberapa rincian (bagian E).

Pengguna meminta proposalnya disesuaikan, baik Bab I maupun Bab III.

## A. Pemetaan butir handoff Abizzar ke naskah

| Butir handoff | Tindakan | Lokasi |
| --- | --- | --- |
| 1. Sumber versi: simulasi pencatatan di prototipe, versi tingkat entri | Simpul "Simulasi pencatatan prototipe (awal: data SIMRS terdeidentifikasi)" → "Versi tingkat entri dan catatan perubahan". Kontrak masukan per entri dengan pengenal pasien tersamar, episode, dokumen, entri, revisi, dan isian | Gambar III.1; III.2.2 paragraf 2 |
| 2. Pemicu pemeriksaan (keputusan 30 Oktober) | Modul baru **M0 Pengatur Pemicu**. Baris baru Tabel III.1: *rule-based* tiap entri disimpan; AI/NLP pada bagian terdampak saat resume medis dibuat atau diubah atau atas permintaan pengguna; AI/NLP penuh sekali sebelum episode ditandai siap diajukan. M3–M4 dinyatakan sebagai konfigurasi evaluasi pada satu versi dokumen per episode | III.2; Tabel III.1; Gambar III.1; I.1 paragraf akhir; I.2 paragraf 2; I.4 butir 7; I.5 tahap 3 |
| 3. Batas deduplikasi | M3 hanya mendeduplikasi dalam satu pemeriksaan untuk evaluasi. Bagian *Claim Review* menerima temuan mentah M2a dan M2b beserta komponen asalnya, bukan keluaran M3. Rekonsiliasi antarpemeriksaan dan antarversi dinyatakan di luar evaluasi individual | III.2.2 paragraf 1; Gambar III.1 (panah "temuan mentah"); I.4 butir 7 |
| 4. Definisi "temuan yang sama" | Bab III: "Dalam satu pemeriksaan, dua temuan sama apabila kategori, aturan atau rujukan, objek informasi, dan lokasi buktinya cocok; rincian kecocokan ditetapkan sebelum pengujian." I.5: rumusan lama ("kesamaan episode, objek informasi, kategori, serta konteks kejadian") diganti dengan definisi ini | III.2.2 paragraf 2; I.5 tahap 3; Tabel III.2 langkah 1 |
| 5. Skema temuan dua lapis | Kontrak keluaran berupa "temuan mentah yang disimpan tanpa diubah". Istilah "skema temuan" dihapus dari Bab III | III.2.2 paragraf 2; Tabel III.2 langkah 1 dan 3 |
| 6. *Evidence locator* | Satu *evidence locator* per lokasi bukti berisi: pengenal (pasien, episode, dokumen, entri, revisi, isian); posisi awal–akhir kutipan dalam isian; dan kutipan persis. Isian kosong ditunjuk tanpa kutipan. M1 mewariskan pengenal entri dan isian ke setiap proposisi | III.2; III.2.2 paragraf 2; Tabel III.2 langkah 2; Gambar III.1 (M1) |
| 7. Istilah "resume medis" dan "padanan resume medis" | Istilah "dokumen ringkasan pelayanan" diganti. I.1 kini mendefinisikan padanan resume medis sebagai dokumen rawat jalan atau IGD yang berfungsi sebagai resume medis tetapi bentuknya berbeda. Batasan dan metodologi memakai "resume medis atau padanannya" | I.1 paragraf 2; I.1 paragraf *gap*; I.2 paragraf 1 dan 3; I.2 pertanyaan 1; I.3 tujuan utama; I.4 butir 1, 3, 6; I.5 tahap 1; III.1; III.2 |
| 7. Penyebutan RSIA | Kemunculan pertama di setiap bab: "rumah sakit ibu dan anak (RSIA) yang menjadi mitra capstone"; sesudahnya "RSIA mitra capstone" | I.1 paragraf 3 dan 4; I.2 pertanyaan 1; I.4 butir 2 dan 9; I.5 tahap 1; III.1; III.2.3 |
| 7. Judul capstone | "Pengembangan Sistem Pemeriksaan Kesesuaian CPPT dan Resume Medis Berbasis Aturan dan AI untuk Mendukung Kesiapan Klaim BPJS" pada sampul, lembar pengesahan, dan lembar identitas | `modular/TA1 bab 1–4.docx`, `…-Draft-Bab1-Bab2.docx`, kedua dokumen gabungan |
| a. Diagram blok | Ditambahkan: Health Data → Claim Review (versi baru dan catatan perubahan); Claim Review → tenaga kesehatan (tindak lanjut) → simulasi pencatatan (perbaikan dicatat sebagai entri baru) → versi baru → M0 (pemeriksaan ulang); Claim Review → M0 (permintaan pemeriksaan penuh sebelum diajukan) | Gambar III.1 dan blok Mermaid |
| b. Rawat jalan | III.1 kini menyebut "rawat inap atau rawat jalan" serta "resume medis atau padanannya". Bab I sudah memuat rawat jalan sejak revisi sebelumnya | III.1 |
| c. Risiko pelaksanaan | Bab I dan Bab III tidak memuat bagian risiko, jadi tidak ada yang diubah. Bab IV masih memuat IV.3 (lihat C.3) | — |
| Tambahan 1. Pemilik pemicu | M0 berada di bagian Danen dan menerima peristiwa versi baru. Bagian *Claim Review* hanya meminta pemeriksaan penuh | III.2; Gambar III.1 |
| Tambahan 2. ID temuan | ID temuan menjadi isi temuan mentah, dibuat saat temuan dibentuk | III.2.2 paragraf 2; Gambar III.1 (simpul temuan mentah) |
| Tambahan 3. Penyimpanan catatan temuan | Tidak menyentuh naskah Danen dan tidak digambar. Raihaan sudah menyetujuinya (bagian E) | — |

## B. Perubahan pendukung agar Bab III tetap 3 halaman

Isi baru dari kedua handoff menambah sekitar 20 baris. Bab III tetap 3 halaman pada render Word (TA1 bab 3 hlm. 12–14; gabungan hlm. 41–43) setelah perubahan berikut:

- **Tabel III.1.** Baris "Pengukuran (M4)" dihapus karena isinya sudah ada di I.4 butir 5 (unit evaluasi) dan I.5 tahap 4 (pencocokan satu-ke-satu). Batasan "bukan … tiap teknik" dipindah ke kalimat pertanyaan penelitian 1 di III.2.2.
- **Huruf tabel.** Huruf kedua tabel Bab III diubah dari 10 pt menjadi 9 pt agar sama dengan tabel Bab IV. Lebar kolom disesuaikan (`TABLE_LAYOUT` di `tools/build_bab34_docx.py`). Huruf badan teks, margin, dan spasi tidak diubah.
- **Gambar III.1.** M1 dibuat satu baris, dan keterangan M2a/M2b dipendekkan karena rinciannya ada pada Tabel III.1.
- **Frasa yang dipangkas:**
  - "yang dihimpun tim capstone";
  - "jadwalnya ada pada Bab IV";
  - "(rincian pada subbab IV.1)" menjadi "(subbab IV.1)";
  - "temuan tumpang tindih buatan" menjadi "temuan ganda buatan";
  - "pustaka pemrosesan teks" menjadi "pustaka NLP";
  - "teks kutipan apa adanya" menjadi "kutipan persis".
- **"Konteks kejadian"** dikeluarkan dari isi temuan mentah. Unsur ini tidak ada di daftar minimal kedua handoff maupun di tabel "Kolom Temuan" dokumen penyelarasan. Label acuan tenaga ahli (I.5 tahap 2) tetap memuatnya.
- **Kalimat "Kedua kontrak disepakati ketiga bagian." dihapus.** Raihaan menulis bahwa kontrak data antarbidang (format versi dan perubahan, *evidence locator*, serta hubungan ID temuan dengan riwayatnya) masih perlu disepakati.
- **Sisa ruang.** Halaman terakhir Bab III menyisakan sekitar 39 pt (sekitar 2 baris). Cadangan sebelumnya sekitar 80 pt.

**Penyelarasan istilah:** "kombinasi *union* setelah deduplikasi" (I.2, I.4) diganti "*union* lalu deduplikasi" agar sama dengan I.1 dan Bab III.

**Lembar pengesahan:** judul capstone baru satu baris lebih panjang, sehingga satu paragraf kosong pemisah dihapus di keempat docx kerangka. Tanpa itu, baris NIP pembimbing terdorong ke halaman baru.

## C. Hal yang perlu dibahas tim (ditunda atas permintaan pengguna)

1. **Definisi "temuan yang sama" dapat membuat deduplikasi lintas komponen tidak pernah terjadi.**
   - Masalahnya: kolom "Aturan atau rujukan" pada `Penyelarasan Pemahaman Capstone.md` berisi ID aturan *rule-based* atau dokumen rujukan RAG. Karena itu, temuan M2a dan M2b untuk ketidaksesuaian yang sama hampir selalu berbeda pada unsur ini, dan M3 tidak menggabungkannya.
   - Akibatnya: pada pencocokan satu-ke-satu, satu ketidaksesuaian dapat terhitung sebagai *true positive* sekaligus *false positive*. *Precision* kombinasi turun, dan kriteria pertanyaan penelitian 1 makin sulit dicapai.
   - Masukan Raihaan: lokasi bukti dapat bergeser antarversi, sehingga aturan pencocokan rinci dibahas Abizzar dan Danen dengan memperhitungkan identitas entri dan revisi. Naskah membatasi definisi pada "dalam satu pemeriksaan".
2. **Isi temuan mentah berbeda dari tabel "Kolom Temuan" dokumen penyelarasan.**
   - Tabel itu juga memuat ID pemeriksaan, waktu dibuat, versi aturan atau model, dan episode pemilik.
   - Kolom lokasi buktinya juga memuat jenis dokumen dan peran (dipersoalkan, pendukung, isian kosong). Usulan Raihaan menambahkan isian dan isian kosong, dan keduanya sudah masuk naskah.
3. **Risiko pelaksanaan pada Bab IV.** Abizzar dan Raihaan sama-sama menyatakan risiko cukup dibahas di dokumen capstone. Namun Bab IV individu masih memuat IV.3 dan Tabel IV.2, dan `CLAUDE.md` Bagian 4 meminta lima risiko utama beserta mitigasinya. Perlu dipastikan ke pembimbing atau templat.
4. **Bab IV belum diselaraskan:**
   - T4 masih memakai kriteria deduplikasi lama.
   - Pembangunan M0 belum ada.
   - Istilah "skema temuan", "dokumen ringkasan pelayanan", dan "RSIA mitra" masih dipakai.
   - Pembuka bab masih merujuk "modul M1–M4".
5. **Bab II belum diselaraskan.** Pembuka Bab II dan II.1 masih mendefinisikan "dokumen ringkasan pelayanan" dan masih memakai "RSIA mitra".
6. **Riwayat perubahan SIMRS.** Raihaan menyatakan riwayat itu tidak tersedia dan sistem hanya melacak perubahan di prototipe. Pernyataan ini belum diverifikasi ke RSIA dan belum dimasukkan ke Bab I. Jika benar, keterbatasan pada I.4 butir 6 (bukti versi prapengajuan tidak tersedia) hampir pasti berlaku.
7. **Kontrak masukan.** Raihaan menyetujui komponen *evidence locator* dan pembedaan entri–revisi. Kode kelompok pasien untuk penautan ibu–bayi belum ia tanggapi.
8. **Judul capstone masih usulan** sampai ditetapkan pembimbing. Raihaan menyetujui judul sementara ini.
9. **Daftar Istilah tim** masih mendefinisikan "analisis semantik" untuk "satu episode rawat inap".
10. **Berkas lama di `modular/`** (`13523136-…-Modular-Bab-III/IV*.docx`) masih memakai judul lama dan tidak dibangun ulang.

## D. Batas pemeriksaan

- Sitasi pada Bab III tidak diubah dan tidak dibuka ulang ke PDF sumber.
- Bahasa diperiksa dengan membaca ulang kalimat yang berubah. Lima kalimat taksa sudah diperbaiki: pemicu "diminta pengguna", "kriteria temuan yang sama dengan bagian …", "yaitu" pada kontrak keluaran, "perbaikan lewat …", dan rujukan "keduanya" pada M1. Audit a09 tidak dijalankan.
- Konsistensi lintas proposal: `BELUM DAPAT DIVERIFIKASI`, karena draf Bab III kedua anggota lain tidak tersedia di repositori.

## E. Tanggapan Raihaan dan dampaknya pada naskah

| Butir Raihaan | Isi | Dampak pada naskah Danen |
| --- | --- | --- |
| 1. Sumber versi | Data SIMRS menjadi kondisi awal, dan perubahan berikutnya dicatat lewat prototipe. Identitas entri tetap, sedangkan revisinya berubah setiap kali disimpan. Riwayat asli SIMRS tidak direkonstruksi | Gambar III.1: "Simulasi pencatatan prototipe (awal: data SIMRS terdeidentifikasi)". Kontrak masukan memuat pengenal entri dan revisi |
| 2. Pemicu | Setuju. Raihaan menyediakan informasi versi baru dan peristiwa perubahan | Tidak ada perubahan (sudah sesuai) |
| 3. Deduplikasi | Setuju. Temuan mentah harus tetap tersimpan dan dapat dirujuk walaupun dikelompokkan Abizzar | Kontrak keluaran: "temuan mentah yang disimpan tanpa diubah" |
| 4. Temuan yang sama | Setuju secara konsep. Lokasi bisa bergeser antarversi, jadi kecocokan persis hanya cocok untuk satu pemeriksaan | Definisi dibatasi "Dalam satu pemeriksaan"; pencocokan lintas versi tetap di bagian *Claim Review* |
| 5. Skema dua lapis | Setuju. Raihaan menyediakan layanan penyimpanan | Tidak ada perubahan |
| 6. *Evidence locator* | Tambahkan identitas isian (*field*), dan sediakan cara menunjuk isian kosong tanpa kutipan | Kontrak masukan memuat isian. *Evidence locator*: posisi kutipan dalam isian; isian kosong ditunjuk tanpa kutipan. M1 mewarisi pengenal entri dan isian. Tabel III.2 langkah 1 menyebut format versi dan perubahan |
| 7. Istilah dan judul | Setuju | Tidak ada perubahan |
| 8. Diagram | Empat alur: versi dan catatan perubahan; peristiwa perubahan → temuan mentah; temuan dan informasi perubahan ke Abizzar; tindak lanjut → perbaikan → versi baru | Keempatnya sudah ada di Gambar III.1 |
| 9. Rawat jalan dan risiko | Setuju rawat jalan masuk lingkup; risiko cukup di dokumen capstone | Rawat jalan sudah ada. Risiko Bab IV ditunda (C.3) |
| 10. Tiga tambahan | Setuju: pemicu di Danen, ID temuan dibuat Danen, dan penyimpanan status lewat layanan Raihaan (log audit akses tetap di Raihaan) | Tidak ada perubahan |
| Catatan evaluasi ulang | Bukti yang berubah atau hilang berbeda dari ketidaksesuaian yang sudah selesai. Penentuan status temuan menjadi tanggung jawab Abizzar | Tidak menyentuh naskah Danen |

## F. Penyelarasan lanjutan Bab II dan Bab IV (27 November 2026)

Butir C.4 dan C.5 dikerjakan; butir C.3 (risiko) tetap ditunda.

- **Bab IV (Markdown, `modular/TA1 bab 4.docx`, gabungan Bab 1–4):**
  - T1: konfirmasi format CPPT dan resume medis atau padanannya; kesepakatan format versi, perubahan, dan pengenal tingkat entri (bagian *Health Data*) serta isi temuan mentah dan kriteria kesamaan temuan (bagian *Claim Review*); masukan berupa entri terdeidentifikasi berpengenal.
  - T2: M1 mewariskan pengenal dokumen, entri, revisi, dan isian serta posisi asal ke setiap proposisi.
  - T3: keluaran berupa temuan mentah dengan ID temuan, komponen asal, dan *evidence locator*.
  - T4 menjadi "Pembangunan M0, M3, dan M4": M0 diuji dengan peristiwa versi buatan; M3 mendeduplikasi temuan dari satu versi dokumen per episode dengan kriteria kesamaan temuan yang disepakati pada T1 (kriteria lama "episode, objek informasi, kategori, dan konteks kejadian" dihapus). Minggu tidak berubah.
  - "RSIA mitra" menjadi "RSIA mitra capstone" (termasuk Tabel IV.2, hanya istilah); "berkas per episode" pada R1 menjadi "entri terdeidentifikasi berpengenal". Isi risiko lainnya tidak diubah.
  - Gambar IV.1: label T4 "Pembangunan M0, M3, dan M4" (dua baris).
- **Bab II (Markdown, `modular/TA1 bab 2.docx`, docx dasar Bab 1–2, gabungan):**
  - Pembuka Bab II: "resume medis atau padanannya dalam satu episode rawat inap, rawat jalan, atau IGD"; RSIA diperkenalkan sebagai "rumah sakit ibu dan anak (RSIA) yang menjadi mitra capstone".
  - II.1: definisi "dokumen ringkasan pelayanan" diganti definisi padanan resume medis yang sama dengan I.1.
- **Belum disentuh:** judul II.1.4 dan Tabel II.1 tetap khusus rawat inap (fokus yang sudah diputuskan); Daftar Istilah ("analisis semantik ... satu episode rawat inap", C.9); berkas lama `modular/13523136-…-Modular-Bab-III/IV*.docx` (C.10).
- **Hasil render Word:** gabungan Bab 1–4 53 hlm. (Bab III hlm. 41–43, Bab IV mulai hlm. 44); gabungan Bab 1–3 49 hlm.; TA1 bab 4 isi bab hlm. 1–6. Peringatan daftar Bab II (Tabel II.1 lama dan keterangan gambar/tabel Bab II yang belum terdaftar) sudah ada sebelumnya dan tidak diubah.

## G. Tanggapan kedua Raihaan (29 November 2026)

| Butir Raihaan | Isi | Dampak pada naskah Danen |
| --- | --- | --- |
| 1. Kode kelompok pasien | Setuju menyediakan pengenal kelompok (sementara `patient_group_id`) buatan sistem, bukan dari SIMRS. Hanya hubungan ibu–bayi terverifikasi yang dikelompokkan; kandidat ambigu tidak; bayi kembar diakomodasi | Kontrak masukan: "kode kelompok ibu–bayi terverifikasi" |
| 2. Isi peristiwa versi baru | Pengenal pasien, episode, dokumen, jenis dokumen, entri, revisi sebelum dan sesudah, jenis perubahan (tambah/ubah/hapus), isian yang berubah, waktu perubahan. Penentuan bagian yang diperiksa tetap di Danen | Tidak ada perubahan teks (M0 dan Tabel III.1 sudah sesuai) |
| 3. Cap waktu pengajuan klaim | Ketersediaan waktu aktual dari RSIA belum pasti; untuk skenario uji dapat dipakai waktu simulasi yang dibedakan dari waktu aktual. Raihaan bertanya kebutuhannya | Teks tidak diubah; I.4 butir 6 sudah menangani ketiadaan bukti waktu. Jawaban disiapkan di draf balasan |
| 4. Riwayat SIMRS | Riwayat versi tidak ada pada alur pengguna yang diketahui, tetapi log tingkat basis data belum dapat disimpulkan tidak ada | Tidak dimasukkan ke Bab I; C.6 diperbarui: belum dapat disimpulkan |
| 5. Sumber teks CPPT | CPPT berupa isian teks terstruktur di SIMRS (tangkapan layar); mekanisme ekspor teks belum dikonfirmasi ke RSIA | Tidak ada perubahan; kontrak dirancang dari struktur CPPT tanpa mengasumsikan ekspor |
| 6. *Evidence locator* | Setuju; versi dokumen dan revisi entri harus dapat diidentifikasi; perlu satu konvensi penghitungan posisi karakter | Tabel III.2 langkah 1: "konvensi posisi" disepakati dengan bagian *Health Data* |
| 7. Diagram | Panah ke-7 diganti "perbaikan dokumen" karena perubahan entri lama menghasilkan revisi, bukan selalu entri baru; panah penyimpanan cukup di narasi | Gambar III.1 dan blok mermaid: "perbaikan dokumen". Kontrak keluaran: temuan mentah "disimpan tanpa diubah di layanan *Health Data*" |
| 8. Temuan yang sama | Setuju kriteria taksonomi bersama, rincian pencocokan diputuskan Danen dan Abi | Teks belum diubah; menunggu Abizzar |
| 9. Penanda selesai | Setuju; penanda merujuk versi dokumen yang diperiksa, termasuk bila nol temuan | Kontrak keluaran: "penanda selesai pemeriksaan per versi dokumen, juga bila tanpa temuan" (perlu konfirmasi Abizzar sebagai penerima) |

Pemadatan agar tetap 3 halaman: "dengan pengenal" menjadi "berpengenal"; posisi dan kutipan persis digabung ("posisi awal–akhir dan kutipan persis dalam isian"); "isian kosong ditunjuk tanpa kutipan" menjadi "isian kosong tanpa kutipan"; "rincian kecocokan" menjadi "rinciannya"; "apabila" menjadi "bila"; dua kalimat tentang pertanyaan penelitian 1 di III.2.2 digabung dengan "sehingga"; "kriteria *omission*" menjadi "*omission*" pada Tabel III.2. Tidak ada klaim yang dihapus.

Render Word: TA1 bab 3 hlm. 12–14, sisa ruang halaman terakhir sekitar 19 pt; gabungan Bab III hlm. 41–43, Bab IV mulai hlm. 44.

Masih terbuka untuk Abizzar: arti unsur "aturan atau rujukan" (kriteria taksonomi bersama), penanda selesai pemeriksaan, dan apakah ID pemeriksaan, waktu dibuat, versi aturan atau model, serta peran lokasi bukti masuk temuan mentah.

## H. Tanggapan Abizzar (30 November 2026)

| Butir Abizzar | Isi | Dampak pada naskah Danen |
| --- | --- | --- |
| 1. Temuan yang sama | "Aturan atau rujukan" diartikan kriteria taksonomi bersama; lokasi bukti cukup beririsan pada isian dan revisi yang sama; berlaku untuk M3. Pencocokan antarpemeriksaan dan antarversi di rekonsiliasi Abizzar | Bab III III.2.2 dan Bab I I.5 tahap 4: "kategori, kriteria taksonomi, dan objek informasi(nya) sama serta lokasi buktinya beririsan pada isian dan revisi yang sama". Butir C.1 selesai |
| 2. Isi temuan mentah | ID pemeriksaan, waktu dibuat, versi aturan atau model, episode pemilik, dan peran lokasi bukti (dipersoalkan, pendukung, isian kosong) masuk temuan mentah | Kontrak keluaran memuat ID temuan dan pemeriksaan, waktu dibuat, versi aturan atau model, kriteria taksonomi, dan peran pada *evidence locator*. Episode pemilik tidak ditulis terpisah karena sudah ada pada pengenal *evidence locator*; daftar peran tidak dirinci karena batas halaman. Butir C.2 selesai |
| 3. Penanda selesai | Isi: ID pemeriksaan, versi dokumen, jumlah temuan (boleh nol); "siap diajukan" hanya bila penanda merujuk versi terbaru | Kontrak keluaran: "penanda selesai (ID pemeriksaan, versi dokumen, dan jumlah temuan, boleh nol)" |
| 4. Diagram | Setuju panah ke-7 "perbaikan dokumen"; panah penyimpanan di narasi; enam panah lain dan nama blok sama | Tidak ada perubahan |
| 5. Konvensi posisi | Usul offset karakter berbasis 0 di dalam isian, posisi akhir eksklusif | Belum ditulis rinci; Tabel III.2 langkah 1 tetap "konvensi posisi" sampai Raihaan (pembaca locator) setuju |
| 6. Istilah | Rawat jalan di RSIA mitra capstone punya resume medis sendiri, jadi "padanan resume medis" tidak dipakai; "pengguna proksi" menjadi "pengguna pengganti" | "Resume medis atau padanannya" menjadi "resume medis" di Bab I (I.2, I.4 butir 1, 3, 6, I.5 tahap 1), Bab II (pembuka, II.1), Bab III (III.1), dan Bab IV (T1, T2). Definisi padanan di I.1 dan II.1 diganti "Istilah yang sama dipakai untuk resume medis pada rawat jalan dan instalasi gawat darurat (IGD)". "Pengguna proksi" menjadi "pengguna pengganti" di Bab I (4 kemunculan), Bab IV (T7, R2), dan Daftar Istilah semua docx; definisi glosarium diawali "Penilai yang berperan ..." agar tidak melingkar |

Catatan: keberadaan resume medis rawat jalan di RSIA berasal dari keterangan Abizzar dan belum diverifikasi penulis ke dokumen RSIA; naskah tidak menyatakannya sebagai fakta, hanya memakai istilah. Syarat I.2 "evaluasi rawat jalan hanya bila CPPT dan resume medisnya tersedia serta memadai" dipertahankan.

Pemadatan Bab III agar tetap 3 halaman: "pengenal pasien tersamar" menjadi "pengenal pasien" (sudah terdeidentifikasi); "posisi awal–akhir" menjadi "posisi"; uraian pemicu bagian terdampak pada Tabel III.1 diringkas; langkah 3 Tabel III.2 diringkas ("dinilai informal oleh penulis (rentan bias, angka tidak dilaporkan)"); lebar Gambar III.1 14,6 cm menjadi 14,0 cm. Render Word: TA1 bab 3 hlm. 12–14, sisa sekitar 7 pt di halaman terakhir (sangat tipis); gabungan Bab III hlm. 41–43, Bab IV hlm. 44.
