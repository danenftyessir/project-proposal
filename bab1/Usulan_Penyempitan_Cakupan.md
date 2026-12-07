# Usulan Penyempitan Cakupan Penelitian *AI/NLP Semantic Claim Intelligence*

> **Status:** `DRAF` · `MENUNGGU KEPUTUSAN TIM` · `MENUNGGU KONFIRMASI PEMBIMBING`
>
> **Tanggal:** 7 Desember 2026 · **Penyusun:** Danendra Shafi Athallah
>
> **Untuk dibahas dengan:** Muhammad Raihaan Perdana, M. Abizzar Gamadrian, Pak Satrio Adi Rukmono, dan Bu Latifa Dwiyanti.
>
> **Acuan:** Bab I resmi (`modular/TA1 bab 1.docx`, sama dengan `bab1/Bab_I_Draft.md`), Bab III revisi 1 Desember 2026 (`bab3/Bab_III_Draft.md`), `Penyelarasan Pemahaman Capstone.md` (30 Oktober 2026), transkrip bimbingan 30 November 2026, dan data klaim *pending* RSIA mitra capstone Mei 2026 (berkas Excel di `RSIA-source/`).
>
> **Penerapan:** teks pada bagian 5 sudah diterapkan ke naskah Bab I, III, dan IV pada 7 Desember 2026 atas persetujuan penulis, dengan penyesuaian yang dicatat pada bagian 10. Keputusan D1–D3 masih menunggu konfirmasi pembimbing, sedangkan D4 dan D5 menunggu anggota tim. Data RSIA disajikan dalam bentuk agregat tanpa pengenal pasien.

## 1. Ringkasan

- Pada bimbingan 30 November 2026, Bu Latifa menilai cakupan penelitian ini terlalu luas dan menyarankan agar fokus ditentukan dari penyebab klaim tertunda yang paling sering. Pak Satrio mengingatkan agar proposal tidak mengunci diri pada solusi yang terlalu spesifik.
- Rancangan sekarang luas pada sisi masalah, tetapi terkunci pada sisi solusi. Sisi masalah mencakup empat kategori ketidaksesuaian untuk seluruh informasi klinis pada rawat inap, rawat jalan, dan IGD. Sisi solusi sudah mengunci mekanisme *union* lalu deduplikasi pada pertanyaan penelitian, tujuan, dan batasan.
- Dari 49 klaim *pending* Mei 2026, tidak ada satu pun yang beralasan kontradiksi antardokumen atau ketidaksesuaian urutan waktu. Ke-18 klaim rawat inap ditandai verifikator sebagai kode diagnosis atau prosedur yang tidak tepat, dan enam di antaranya dinilai tidak didukung bukti pelayanan.
- **Usulan:** penelitian individual memeriksa satu hal, yaitu apakah setiap diagnosis dan tindakan pada resume medis didukung oleh CPPT dalam episode rawat inap yang sama. Mekanisme penggabungan dipindahkan dari Bab I ke pilihan rancangan di Bab III.
- Usulan ini berdampak pada Bab I, Bab III, dan Bab IV. Usulan ini juga menyentuh dua kesepakatan tim, yaitu daftar jenis ketidaksesuaian dan definisi temuan yang sama. Keputusan yang diminta tercantum pada bagian 7, dan status penerapannya pada bagian 10.

## 2. Dasar usulan

### 2.1 Arahan bimbingan 30 November 2026

| Waktu | Pembicara | Inti arahan |
| --- | --- | --- |
| 0:14:46 | Bu Latifa | "Tidak sesuai" harus jelas: tidak sesuai antara apa dan menurut aturan apa. |
| 0:17:19 | Bu Latifa | Kategori kontradiksi sangat lebar. Contoh eGFR pada penyakit ginjal menunjukkan bahwa sistem harus mengetahui atribut yang dicari untuk setiap penyakit, padahal satu rumah sakit menangani banyak penyakit. Cari tahu penyebab klaim paling sering dikembalikan, kerjakan yang paling penting lebih dahulu, dan perhatikan batas waktu. |
| 0:21:12 | Bu Latifa | Pemeriksaan manual oleh BPJS kemungkinan besar berfokus pada kelengkapan. Ekstrak isi dokumen, lalu petakan terhadap kebutuhannya. |
| 0:24:06 | Bu Latifa | Contoh pembagian kerja: ada daftar butir yang wajib ada, isinya diisi dari dokumen, lalu butir yang kosong atau salah menentukan tindak lanjut. |
| 1:15:22–1:17:47 | Bu Latifa | Buat sederhana dan gambarkan garis besarnya lebih dahulu. |
| 1:18:27 | Pak Satrio | Pada tahap proposal, jangan membatasi diri dengan solusi yang terlalu spesifik. |
| 1:20:11–1:24:00 | Pak Satrio | Batas tiga halaman adalah latihan abstraksi untuk memilih bagian yang esensial. |

Kedua arahan itu sejalan: masalah perlu disempitkan, sedangkan pilihan solusi perlu dilonggarkan.

### 2.2 Data klaim *pending* Mei 2026

Berkas sumber memuat 50 baris. Satu SEP (alasan rawat inap kurang dari 6 jam) tercatat dua kali, sehingga klaim uniknya berjumlah 49. Angka ini sama dengan `Penyelarasan Pemahaman Capstone.md`. Label jenis *pending* ditulis apa adanya dari kolom verifikator; kolom alasan merupakan ringkasan teks verifikator.

| Rawat | Jenis *pending* (label verifikator) | Alasan (ringkasan) | Klaim |
| --- | --- | --- | --- |
| Jalan | "Konfirmasi penagihan Klaim pada RS Khusus tidak tepat" | Diagnosis sekunder Z37 tidak diinput pada persalinan | 31 |
| Inap | "Konfirmasi kode diagnosa atau prosedur tidak tepat: Console Algoritma" | Tagihan seksio sesarea tanpa riwayat kunjungan poli kebidanan | 6 |
| Inap | (sama) | Konfirmasi indikasi seksio sesarea atau indikasi rawat inap faringitis akut | 2 |
| Inap | (sama) | Kode prosedur repair episiotomi | 2 |
| Inap | (sama) | Rawat inap kurang dari 6 jam ditagihkan sebagai RJTL | 1 |
| Inap | "Konfirmasi kode diagnosa atau prosedur tidak tepat: tidak didukung bukti pelayanan" | Bukti pemberian cairan untuk diagnosis dehidrasi | 4 |
| Inap | (sama) | Hasil laboratorium sebelum dan sesudah transfusi untuk diagnosis anemia | 1 |
| Inap | (sama) | Partograf tidak ada | 1 |
| Inap | "Konfirmasi kode diagnosa atau prosedur tidak tepat: belum sesuai dengan Standar Pelayanan" | Hasil laboratorium leukosit bayi baru lahir | 1 |

Pembacaan data:

- Klaim rawat inap berjumlah 18 dari 49 klaim, tetapi mencakup 90,8% nilai pengajuan yang tertunda.
- Seluruh klaim rawat inap tertunda karena verifikator meragukan diagnosis atau prosedur yang dikodekan. Keraguan itu menyangkut indikasi, bukti pendukung, atau ketepatan kodenya.
- Tidak ada alasan yang menyebut informasi CPPT dan resume medis saling bertentangan atau berbeda urutan waktunya. Kategori *contradiction* dan *contextual/temporal mismatch* tidak muncul pada data ini.
- Data ini hanya mencakup satu bulan di satu rumah sakit dan tidak menunjukkan bahwa ketidaksesuaian CPPT dan resume medis menyebabkan klaim tertunda. Usulan ini memakai data tersebut untuk menentukan prioritas, bukan untuk menyatakan hubungan sebab-akibat.

### 2.3 Pemeriksaan berkas klaim

Berkas klaim pada `RSIA-source/RANAP` (98 PDF) dan `RSIA-source/RAJAL` (84 PDF) diperiksa secara otomatis pada lapisan teksnya. Isi halaman yang berupa gambar tidak ikut terbaca.

- Berkas klaim untuk ke-49 klaim tertunda tersedia di salah satu dari kedua folder tersebut.
- Resume medis terdapat pada 98 dari 98 berkas rawat inap dan 83 dari 84 berkas rawat jalan. Kata "CPPT" atau "catatan perkembangan" tidak ditemukan pada satu pun dari 182 berkas. Teks CPPT untuk penelitian harus diperoleh dari ekspor SIMRS, bukan dari berkas klaim.
- Ke-31 berkas rawat jalan dengan alasan Z37 memuat kode Z48 dan kata "kontrol", tetapi tidak memuat kata "persalinan" atau "partus". Indikasi awalnya, kunjungan tersebut merupakan kontrol pascabedah atau pascapersalinan, sehingga persalinannya tercatat pada episode sebelumnya. Bila indikasi ini benar, alasan Z37 tidak dapat diperiksa dari CPPT dan resume medis dalam satu episode. Riwayat kunjungan sebelumnya juga sudah dikeluarkan dari lingkup tim.
- Temuan pada butir sebelumnya berbeda dengan keterangan `Penyelarasan Pemahaman Capstone.md` ("Persalinan tercatat, tetapi kode Z37 tidak ada"). Tiga sampai lima berkas perlu dibuka manual dan ditanyakan kepada koder RSIA sebelum indikasi ini dipakai (keputusan D7).

### 2.4 Masalah pada rancangan sekarang

| Aspek | Rancangan sekarang | Masalah |
| --- | --- | --- |
| Objek informasi | Tidak dirinci. Definisi *omission* memakai frasa "informasi relevan". | Pertanyaan Bu Latifa (0:14:46) belum terjawab, dan aturan *rule-based* tidak memiliki batas. |
| Kategori | Empat kategori (I.1) | Dua kategori tidak muncul pada data *pending*. Kategori *contradiction* menuntut pengetahuan per penyakit, seperti contoh eGFR. |
| Jenis perawatan | Rawat inap dan rawat jalan bersyarat (I.2); IGD disebut pada I.4 butir 1–2 | Pertanyaan penelitian hanya memisahkan rawat inap dan rawat jalan, sehingga kedudukan IGD tidak konsisten. Pelaporan per jenis perawatan juga menggandakan jumlah hasil. |
| Mekanisme penggabungan | *Union* lalu deduplikasi ditulis pada I.1, I.2, tujuan khusus 3, I.4 butir 7, dan I.5 langkah 3 | Tabel III.1 menyebut *union* sebagai pilihan awal yang dapat berubah. Bila pilihan itu berubah, pertanyaan penelitian ikut berubah. |
| Definisi temuan yang sama | I.5 langkah 3 memakai kategori, kriteria taksonomi, objek informasi, dan lokasi bukti | Kontrak keluaran III.2.2 tidak memuat objek informasi dan kriteria taksonomi. |

## 3. Pilihan penyempitan

| Opsi | Isi | Kelebihan | Kekurangan |
| --- | --- | --- | --- |
| **A (rekomendasi).** Dukungan CPPT terhadap diagnosis dan tindakan | Setiap diagnosis dan tindakan pada resume medis diperiksa: apakah CPPT dalam episode rawat inap yang sama memuat dasarnya? Pernyataan CPPT yang bertentangan dengan butir itu juga dihitung sebagai tidak didukung. | Paling dekat dengan alasan *pending* rawat inap (indikasi dan bukti diagnosis). Menjawab pertanyaan "tidak sesuai antara apa". Aturan dapat dibatasi pada daftar diagnosis terpilih, sehingga menjawab contoh eGFR. RAG tetap relevan karena bukti dicari dalam teks bebas CPPT. Pelabelan menjadi penilaian per butir. | Arah sebaliknya (diagnosis di CPPT yang tidak dicantumkan pada resume) tidak diperiksa. Kasus positif dapat sedikit. Pembeda dari Zeba dkk. perlu dirumuskan ulang. |
| **B.** Kelengkapan butir wajib (daftar periksa) | Penelitian mengekstrak butir wajib dari dokumen dan menandai butir yang kosong; bagian Abizzar menyusun daftar periksa (Bu Latifa 0:24:06). | Paling dekat dengan contoh Bu Latifa dan paling sederhana. | Kekosongan pada data *pending* menyangkut dokumen pendukung terpisah, yang berada di luar lingkup tim. Tugas berubah menjadi ekstraksi, sehingga perbandingan *rule-based*, RAG, dan kombinasinya serta celah pada Bab II kehilangan dasar. Pembagian kerja dengan Abizzar juga berubah. |
| **C.** Empat kategori dipertahankan dengan objek dibatasi | Keempat kategori tetap dipakai, tetapi hanya untuk diagnosis dan tindakan. | Perubahan Bab I paling sedikit. | Pelabelan tetap memakai empat kategori. Dua kategori tidak muncul pada data, dan kontradiksi atau ketidaksesuaian waktu pada diagnosis sulit dibedakan dari perkembangan klinis. |

Opsi A direkomendasikan karena mempersempit masalah secara nyata dan tetap mempertahankan pertanyaan penelitian tentang kombinasi *rule-based* dan RAG.

## 4. Rincian usulan (Opsi A)

### 4.1 Yang diperiksa

- **Objek:** setiap diagnosis (utama dan sekunder) dan tindakan pada resume medis. Butir-butir ini merupakan sumber pengodean INA-CBG (Kementerian Kesehatan Republik Indonesia, 2021, hlm. 23; sudah dirujuk pada I.1).
- **Pertanyaan per butir:** apakah CPPT dalam episode yang sama memuat dasar butir tersebut, misalnya temuan klinis, hasil pemeriksaan yang dicatat di CPPT, tindakan yang dilaksanakan, atau indikasinya?
- **Tidak didukung:** CPPT tidak memuat dasarnya, atau CPPT menyatakan sebaliknya (misalnya diagnosis yang sudah disingkirkan).
- **Perkembangan klinis:** diagnosis yang baru ditegakkan pada akhir episode tetap dinilai didukung apabila dasarnya tercatat di CPPT. Pengecualian pada I.1 dengan demikian tetap berlaku tanpa kategori tersendiri.
- **Informasi lain pada CPPT,** seperti riwayat alergi, obat, dan tanda vital, hanya dipakai sebagai bukti.

### 4.2 Yang dikeluarkan dari penelitian individual

| Hal | Perlakuan yang diusulkan | Alasan |
| --- | --- | --- |
| *Contradiction* dan *contextual/temporal mismatch* pada informasi selain diagnosis dan tindakan | Saran penelitian lanjutan | Tidak muncul pada data *pending* dan menuntut pengetahuan per penyakit |
| Diagnosis atau tindakan yang tercatat di CPPT, tetapi tidak dicantumkan pada resume medis | Saran penelitian lanjutan atau ditambahkan bila waktu memungkinkan (D1) | Menuntut pengenalan seluruh diagnosis dan tindakan dalam teks bebas CPPT dan tidak terwakili pada data *pending* |
| Ketepatan kode (contoh: episiotomi) dan kode wajib (contoh: Z37) | Di luar pertanyaan penelitian 1; diputuskan tim (D4) | Memerlukan pengetahuan pengodean; alasan Z37 kemungkinan bersifat lintas episode (2.3) |
| Data ibu–bayi yang tidak sejalan | Diputuskan tim (D4) | Termasuk tugas Danendra pada `Penyelarasan` dan berkaitan dengan judul Raihaan |
| Data administratif episode (rawat inap kurang dari 6 jam) | Dapat dibuat sebagai aturan sederhana capstone di luar pertanyaan penelitian 1 (D4) | Cukup diperiksa dari jam masuk dan keluar |
| Indikasi terhadap rekomendasi TKMKB | Saran penelitian lanjutan | Memerlukan rujukan di luar CPPT dan resume medis |
| Rawat jalan | Di luar pertanyaan penelitian 1 dan 2 (D2) | Keberadaan CPPT rawat jalan belum pasti (`Penyelarasan`, butir terbuka 4), dan alasan *pending* rawat jalan tidak bergantung pada CPPT |
| IGD yang berdiri sendiri | Dihapus dari I.4 butir 1–2 | Tidak termasuk lingkup tim. Menurut `Penyelarasan`, IGD yang berlanjut ke rawat inap pada hari yang sama dan IGD lebih dari 6 jam tetap menjadi bagian episode rawat inap |

### 4.3 Yang dilonggarkan

- **Mekanisme penggabungan.** Bab I cukup menyebut "kombinasi". *Union* lalu deduplikasi tetap menjadi pilihan awal pada Tabel III.1 (P3), sesuai arahan Pak Satrio (1:18:27).
- **Cakupan aturan *rule-based*.** Cakupan ini menjadi keputusan rancangan baru di Tabel III.1. Alternatifnya adalah (a) seluruh diagnosis dan tindakan; (b) daftar diagnosis dan tindakan yang paling sering muncul pada data pengembangan, dengan kriteria yang disepakati bersama tenaga ahli; atau (c) hanya diagnosis yang muncul pada data *pending*. Pilihan awalnya (b), sedangkan M2b tetap memeriksa seluruh butir. Panjang daftar ditetapkan setelah data pengembangan tersedia.
- **Peran LLM pada M1.** Butir diagnosis dan tindakan pada resume medis sudah berupa isian terpisah, dan entri CPPT sudah berpengenal. Pemecahan proposisi berbasis LLM mungkin tidak lagi diperlukan. Bila M1 tidak memakai LLM, konfigurasi *rule-based* benar-benar bebas LLM. Akibatnya, catatan validitas pada III.2.2 dan risiko R4 pada Bab IV berubah (D6).

### 4.4 Perbandingan beban kerja

| Aspek | Rancangan sekarang | Usulan |
| --- | --- | --- |
| Objek informasi | Seluruh informasi klinis, tidak dirinci | Diagnosis dan tindakan pada resume medis |
| Jenis ketidaksesuaian | Empat kategori | Satu jenis: tidak didukung CPPT, termasuk yang bertentangan |
| Arah pemeriksaan | Dua arah | Dari resume medis ke CPPT |
| Jenis perawatan yang dievaluasi | Rawat inap, rawat jalan bersyarat, dan IGD pada batasan | Rawat inap, termasuk IGD yang menjadi bagian episode rawat inap |
| Hasil yang dilaporkan | Dua pertanyaan × dua jenis perawatan | Dua pertanyaan × satu jenis perawatan |
| Aturan *rule-based* | Per kategori untuk seluruh informasi | Kriteria dukungan untuk daftar diagnosis dan tindakan terpilih |
| Pelabelan tenaga ahli | Mencari temuan bebas dalam empat kategori | Menilai setiap butir resume sebagai didukung atau tidak didukung |
| Kriteria temuan yang sama | Kategori, kriteria taksonomi, objek informasi, dan lokasi bukti yang beririsan | Butir diagnosis atau tindakan yang sama pada isian dan revisi yang sama |
| Mekanisme penggabungan | Dikunci di Bab I | Pilihan awal di Bab III |

## 5. Draf rumusan baru

Bagian ini hanya memuat kalimat yang berubah. Kalimat lain dipertahankan. Teks usulan ditulis sebagai naskah sehingga tidak memuat nomor keputusan.

### 5.1 Bab I

**I.1, paragraf data *pending*.** Kalimat pertama diganti; kalimat tentang Permenkes 26/2021, Simbolon dan Gani (2023), serta penolakan asumsi sebab-akibat dipertahankan.

- Sekarang: "Data klaim *pending* Mei 2026 menunjukkan alasan yang beragam, antara lain diagnosis yang tidak diinput, konfirmasi indikasi klinis, kelengkapan dokumen pendukung, dan ketepatan pengodean."
- Usulan: "Pada Mei 2026, RSIA mitra capstone mencatat 49 klaim *pending*. Sebanyak 31 klaim rawat jalan tertunda karena satu alasan, yaitu diagnosis sekunder Z37 tidak diinput. Ke-18 klaim rawat inap, yang mencakup 90,8% nilai klaim tertunda, ditandai verifikator sebagai kode diagnosis atau prosedur yang tidak tepat; enam di antaranya dinilai tidak didukung bukti pelayanan."

**I.1, paragraf kategori.** Kalimat pertama dan kedua dipertahankan; kalimat ketiga, kalimat keempat, dan daftar empat kategori diganti.

- Usulan: "Karena pengodean mengambil diagnosis dan tindakan dari resume medis, penelitian ini memeriksa apakah setiap diagnosis dan tindakan pada resume medis didukung oleh CPPT dalam episode yang sama. Diagnosis atau tindakan dinilai tidak didukung apabila CPPT tidak memuat dasarnya atau menyatakan sebaliknya. Dasar tersebut dapat berupa temuan klinis, hasil pemeriksaan yang dicatat, atau indikasi. Diagnosis yang baru ditegakkan pada akhir episode tetap dinilai didukung apabila dasarnya tercatat di CPPT."

**I.1, paragraf terakhir.**

- Sekarang: "Capstone mengembangkan dua komponen pemeriksaan untuk keempat kategori tersebut, … Untuk evaluasi, keluaran keduanya pada versi dokumen yang sama disatukan dengan mekanisme *union* lalu dideduplikasi. Penggabungan ini tidak menurunkan *recall* dibandingkan komponen terbaik, tetapi dapat menurunkan *precision*, sehingga keunggulan kombinasi tidak diasumsikan sebelum pengujian."
- Usulan: "Capstone mengembangkan dua komponen pemeriksaan, yaitu pemeriksaan berbasis aturan (*rule-based*) dan pemeriksaan kecerdasan artifisial serta pemrosesan bahasa alami (AI/NLP) berbasis *retrieval-augmented generation* (RAG). Keluaran keduanya digabungkan untuk evaluasi, dan keunggulan kombinasi tidak diasumsikan sebelum pengujian." Kalimat terakhir paragraf ini dipertahankan.

**I.2, paragraf pertama.**

- Usulan: "Persoalan utama penelitian ini adalah bagaimana memeriksa secara sistematis apakah diagnosis dan tindakan pada resume medis didukung oleh CPPT dalam satu episode rawat inap. Pemeriksaan perlu membedakan diagnosis atau tindakan yang tidak memiliki dasar di CPPT dari diagnosis atau tindakan yang dasarnya dicatat dengan istilah, singkatan, atau waktu yang berbeda." Kalimat ketiga tentang alasan dan rujukan bukti dipertahankan.

**I.2, paragraf kedua.**

- Sekarang: "Kedua komponen diarahkan pada taksonomi ketidaksesuaian yang sama. Pada versi dokumen yang sama, keluaran keduanya digabungkan menggunakan mekanisme *union* lalu dideduplikasi."
- Usulan: "Kedua komponen memeriksa butir diagnosis dan tindakan yang sama, lalu keluarannya digabungkan pada versi dokumen yang sama."

**I.2, pengantar pertanyaan penelitian.** Kalimat "Keduanya dijawab secara terpisah untuk rawat inap dan rawat jalan. Evaluasi rawat jalan hanya dilakukan apabila CPPT dan resume medisnya tersedia serta memadai untuk diperiksa." dihapus.

**Pertanyaan penelitian 1.** Ambang tidak diubah.

- Usulan: "Bagaimana kemampuan kombinasi pemeriksaan *rule-based* dan AI/NLP berbasis RAG dalam mendeteksi diagnosis dan tindakan pada resume medis yang tidak didukung CPPT pada episode rawat inap kasus kebidanan dan anak di RSIA mitra capstone, ditinjau dari pencapaian *precision* dan *recall* masing-masing sekurang-kurangnya 0,80 serta nilai kedua metrik yang lebih tinggi daripada hasil masing-masing komponen pada data uji dan label acuan yang sama?"

**Pertanyaan penelitian 2.** Frasa "untuk setiap jenis perawatan" dihapus.

**I.3.**

- Tujuan utama, usulan: "Tujuan utama penelitian ini adalah membangun dan mengevaluasi komponen analisis semantik untuk membentuk temuan diagnosis dan tindakan pada resume medis yang tidak didukung CPPT dalam satu episode rawat inap, serta mengevaluasi ketepatan deteksi dan kejelasan alasan maupun rujukan dari kombinasi pemeriksaan berbasis aturan dan AI/NLP berbasis RAG."
- Tujuan khusus 1, usulan: "Menyusun dan menerapkan definisi operasional dukungan CPPT terhadap diagnosis dan tindakan pada resume medis."
- Tujuan khusus 3, usulan: "Menggabungkan keluaran pemeriksaan *rule-based* dan AI/NLP berbasis RAG."
- Kalimat "Kedua ukuran keberhasilan utama dilaporkan secara terpisah untuk rawat inap dan rawat jalan." dihapus.

**I.4.**

- Butir 1, usulan: "Penelitian memeriksa apakah diagnosis (utama dan sekunder) dan tindakan pada resume medis didukung oleh CPPT dalam satu episode rawat inap. Informasi lain pada CPPT, seperti riwayat alergi, obat, dan tanda vital, dipakai sebagai bukti pendukung."
- Butir 2, usulan: "Penelitian dibatasi pada episode rawat inap kasus kebidanan dan anak di RSIA mitra capstone."
- Butir 3, kalimat terakhir, usulan: "Dengan demikian, dukungan terhadap diagnosis dan tindakan dinilai hanya berdasarkan isi CPPT."
- Butir 4, usulan: "Satu episode rawat inap menjadi unit sampling sesuai ketentuan INA-CBG dalam Permenkes 26/2021, termasuk pelayanan yang menjadi bagian dari episode tersebut."
- Butir 7: frasa "kombinasi *union* lalu deduplikasi" diganti menjadi "kombinasi keduanya".
- Butir 9, usulan: "Kesimpulan penelitian dibatasi pada data, episode rawat inap kasus kebidanan dan anak, dokumen, definisi ketidaksesuaian, serta konfigurasi yang diuji di RSIA mitra capstone." Kalimat kedua dipertahankan.

**I.5.**

- Langkah 2, dua kalimat pertama, usulan: "Dua tenaga ahli secara independen menilai setiap diagnosis dan tindakan pada resume medis data uji sebagai didukung atau tidak didukung CPPT. Setiap label tidak didukung mencakup episode, diagnosis atau tindakan yang dipersoalkan, alasan, dan bukti pendukung."
- Langkah 3, usulan: kalimat "Kedua komponen diarahkan untuk memeriksa seluruh kategori ketidaksesuaian yang sama." diganti menjadi "Kedua komponen memeriksa seluruh butir diagnosis dan tindakan yang sama." Kalimat "Keluaran masing-masing komponen memuat kategori, alasan, rujukan, dan lokasi bukti." diganti menjadi "Keluaran masing-masing komponen memuat butir diagnosis atau tindakan yang dipersoalkan, alasan, rujukan, dan lokasi bukti." Dua kalimat tentang penggabungan diganti menjadi "Pada versi dokumen yang sama, hasil keduanya kemudian digabungkan. Dua temuan dianggap sama apabila menunjuk butir diagnosis atau tindakan yang sama pada isian dan revisi resume medis yang sama."
- Langkah 4: frasa "secara terpisah untuk rawat inap dan rawat jalan" dihapus, dan "di luar taksonomi penelitian" diganti menjadi "di luar definisi ketidaksesuaian penelitian".
- Langkah 5: frasa "secara terpisah pada rawat inap dan rawat jalan" dihapus.

### 5.2 Bab III

**III.1, paragraf kedua.** Kalimat pertama dipertahankan; kalimat kedua dan ketiga diganti.

- Usulan: "Pada Mei 2026, ke-18 klaim rawat inap yang tertunda di RSIA mitra capstone ditandai verifikator sebagai kode diagnosis atau prosedur yang tidak tepat; pada empat klaim, misalnya, verifikator meminta bukti pemberian cairan untuk diagnosis dehidrasi. Yang diharapkan adalah diagnosis dan tindakan pada resume medis yang tidak didukung CPPT dalam episode yang sama teridentifikasi sebelum pengodean. Diagnosis yang dasarnya tercatat dengan istilah atau pada waktu yang berbeda tetap dinilai didukung (subbab I.1)."

**III.1, paragraf ketiga.** Frasa "putusan biner tanpa jenis ketidaksesuaian" tidak dapat lagi dipakai sebagai pembeda karena usulan ini juga menilai setiap butir secara biner. Pembeda yang tersisa adalah sumber resume (ditulis DPJP, bukan LLM), CPPT yang terdiri atas banyak entri, bahasa, dan perbandingan tiga konfigurasi.

- Usulan: "Dietrich dan Stubbert (2026, hlm. 96–98, 100) memeriksa satu catatan pemulangan, sedangkan Zeba dkk. (2026, hlm. 1–4, 15) menilai ringkasan buatan model bahasa besar (LLM); data keduanya berbahasa Inggris." Kalimat tentang Ijadi Maghsoodi dkk. dipertahankan. Kalimat terakhir diganti menjadi "Pembandingan pemeriksaan *rule-based*, AI/NLP berbasis RAG, dan kombinasinya untuk memeriksa dukungan CPPT terhadap diagnosis dan tindakan pada resume medis berbahasa Indonesia belum ada (subbab II.1–II.4)."

**Gambar III.1.**

- Catatan titik masalah diganti menjadi "Titik masalah: tidak ada langkah yang memeriksa apakah diagnosis dan tindakan pada resume medis didukung CPPT sebelum dikodekan".
- Cabang "[tertunda]" diberi catatan "Mei 2026: 18 klaim rawat inap tertunda karena kode diagnosis atau prosedur dinilai tidak tepat".
- Keterangan sumber gambar ditambah "data klaim *pending* RSIA mitra capstone, Mei 2026".

**III.2, pembuka.** Kalimat tentang M3 diganti menjadi "Untuk evaluasi di luar alur pemeriksaan, M3 menggabungkan temuan keduanya per butir diagnosis atau tindakan pada satu versi dokumen per episode, dan M4 mengukur ketiga konfigurasi." Kalimat tentang M1 menunggu D6.

**Tabel III.1, baris baru.**

| Persoalan | Alternatif dan pilihan awal | Alasan dan batas |
| --- | --- | --- |
| P4. Aturan *rule-based* memerlukan kriteria dukungan per diagnosis atau tindakan. | (a) seluruh diagnosis dan tindakan, (b) daftar yang paling sering muncul pada data pengembangan dengan kriteria yang disepakati tenaga ahli, atau (c) hanya diagnosis pada data klaim *pending*. Pilihan awal: (b) pada M2a. | (a) menuntut kriteria untuk setiap penyakit dan (c) terlalu sedikit untuk evaluasi. Batas: butir di luar daftar hanya diperiksa M2b. |

Baris P1 menunggu D6.

**III.2.2, kontrak keluaran.**

- Sekarang: "Keluarannya adalah temuan mentah berisi kategori, alasan, rujukan, komponen asal, dan lokasi bukti …"
- Usulan: "Keluarannya adalah temuan mentah berisi butir diagnosis atau tindakan yang dipersoalkan, jenis ketidaksesuaian, alasan, rujukan, komponen asal, dan lokasi bukti …"

Perubahan ini sekaligus menutup selisih antara kontrak keluaran dan kriteria temuan yang sama pada I.5. Ruang halaman Bab III saat ini hampir nol (baris terakhir pada y = 750 pt dari batas 754 pt). Penambahan pada III.1 perlu diimbangi dengan pemadatan paragraf literatur dan, bila D6 memutuskan M1 tanpa LLM, penghapusan kalimat validitas tentang M1 pada III.2.2.

### 5.3 Bab IV

| Lokasi | Perubahan |
| --- | --- |
| T1 | "menetapkan definisi operasional keempat kategori ketidaksesuaian" menjadi "menetapkan definisi operasional dukungan CPPT serta daftar diagnosis dan tindakan untuk aturan *rule-based*" |
| T2 | Menunggu D6 (penyusunan *prompt* pemecah proposisi mungkin dihapus) |
| T3 | "aturan eksplisit per kategori" menjadi "kriteria dukungan untuk daftar diagnosis dan tindakan terpilih" |
| T6 | Frasa tentang pelaporan rawat inap dan rawat jalan secara terpisah dihapus |
| R4 | Menunggu D6 (kalimat "karena M1 memakai LLM, perubahan itu memengaruhi ketiga konfigurasi") |

## 6. Dampak lintas bab dan lintas proposal

| Bagian atau pihak | Dampak | Tindakan |
| --- | --- | --- |
| Bab I | I.1–I.5 (bagian 5.1) | Diterapkan setelah D1–D3 |
| Bab II | Istilah keempat kategori tidak ditemukan pada II.1–II.4 | Tidak ada perubahan; diperiksa ulang setelah D1 |
| Bab III | III.1, Gambar III.1, III.2, Tabel III.1, dan III.2.2 | Diterapkan setelah D1–D3; jumlah halaman diukur ulang pada render Word |
| Bab IV | T1, T3, T6, serta T2 dan R4 bila D6 berubah | Diterapkan bersama Bab III |
| Abizzar | Daftar jenis ketidaksesuaian (`Penyelarasan`, butir terbuka 1) dan definisi temuan yang sama yang disepakati 30 November ikut berubah. Contoh Z37 pada skema temuan perlu dicek terhadap 2.3. Metrik temuan ganda pada rumusan 3 mungkin terdampak. | Dibahas sebelum naskah diubah (D5) |
| Raihaan | Aturan ibu–bayi tercatat sebagai tugas Danendra pada `Penyelarasan`. Bila aturan itu keluar dari bidang Danendra, alasan frasa "lintas episode" pada judul Raihaan perlu ditinjau. Kebutuhan ekspor menyempit menjadi isian diagnosis dan tindakan resume medis serta entri CPPT. | Dibahas sebelum naskah diubah (D4) |
| `Penyelarasan Pemahaman Capstone.md` | Status rawat jalan, daftar jenis, status Z37 ("Masuk"), dan pembagian aturan | Diperbarui oleh tim setelah keputusan |

## 7. Keputusan yang diminta

| ID | Pertanyaan | Pilihan | Rekomendasi | Diputuskan oleh | Status |
| --- | --- | --- | --- | --- | --- |
| D1 | Objek dan jenis ketidaksesuaian penelitian individual | Opsi A, B, atau C; pada Opsi A, arah CPPT ke resume medis ditambahkan atau tidak | Opsi A, satu arah | Danendra, dikonfirmasi pembimbing; daftar jenis capstone oleh tim | `MENUNGGU PEMBIMBING` (Opsi A satu arah diterapkan) |
| D2 | Jenis perawatan pada pertanyaan penelitian 1 dan 2 | Rawat inap saja, atau rawat inap dan rawat jalan bersyarat seperti sekarang | Rawat inap saja | Danendra dan pembimbing; tim karena rawat jalan termasuk lingkup capstone | `MENUNGGU PEMBIMBING` (rawat inap saja diterapkan) |
| D3 | Mekanisme penggabungan dikeluarkan dari Bab I | Ya atau tidak | Ya | Danendra dan pembimbing | `MENUNGGU PEMBIMBING` (diterapkan) |
| D4 | Aturan di luar pertanyaan penelitian 1 (Z37, rawat inap kurang dari 6 jam, ibu–bayi, ketepatan kode) | Tetap dibangun Danendra tanpa dievaluasi, dipindahkan ke anggota lain, atau ditunda | Dibahas tim; tidak diputuskan sepihak karena berdampak pada judul Raihaan | Tim | `MENUNGGU ANGGOTA` |
| D5 | Definisi temuan yang sama menjadi per butir diagnosis atau tindakan | Ya atau tidak | Ya | Danendra dan Abizzar | `MENUNGGU ANGGOTA` (sudah ditulis di I.5 langkah 3) |
| D6 | Peran LLM pada M1 | Tetap memakai LLM atau tanpa LLM | Dikaji setelah contoh ekspor SIMRS diterima | Danendra | `DIPUTUSKAN` sementara: M1 tetap berbasis LLM sampai contoh ekspor SIMRS diterima |
| D7 | Verifikasi alasan Z37 | Membuka tiga sampai lima berkas secara manual dan bertanya kepada koder RSIA | Dikerjakan sebelum rapat tim | Danendra dan Abizzar, ditanyakan ke RSIA mitra | `MENUNGGU DATA` |
| D8 | Judul individual ("... Pemeriksaan Konsistensi Dokumentasi Klinis ...") lebih luas daripada cakupan baru | Dipertahankan atau disempitkan | Disempitkan, misalnya "... Pemeriksaan Dukungan CPPT terhadap Diagnosis dan Tindakan pada Resume Medis ..." | Danendra dan pembimbing | `TERBUKA` (judul sementara dipertahankan) |

Hal terkait yang diputuskan terpisah: ambang *precision* pada Bab I (0,80 dan lebih tinggi daripada setiap komponen) berbeda dengan usulan awal `Penyelarasan` (presisi ≥ 0,70). Ambang ini tidak diubah oleh usulan ini dan perlu disepakati bersama pembimbing.

## 8. Risiko dan batas usulan

1. **Kasus positif dapat sedikit.** Bila hampir semua butir didukung CPPT, label "tidak didukung" menjadi jarang dan interval kepercayaan melebar. Prevalensinya perlu dihitung pada data pengembangan di T1. Bila terlalu sedikit, pertimbangkan penambahan arah CPPT ke resume medis (D1) atau penambahan data.
2. **Data *pending* hanya mencakup satu bulan di satu rumah sakit.** Data ini dipakai untuk menentukan prioritas, bukan bukti sebab-akibat. Bab I tetap tidak mengasumsikan hubungan sebab-akibat.
3. **Teks CPPT tidak ada pada berkas klaim.** Risiko R1 pada Bab IV tetap berlaku. Penyempitan mengurangi isian yang dibutuhkan, tetapi tidak menghapus risiko ini.
4. **Kontribusi dapat tampak lebih kecil.** Jawaban yang disiapkan: cakupan dipilih berdasarkan data dan kelayakan waktu, sedangkan jenis lain menjadi saran penelitian lanjutan.
5. **Pemeriksaan berkas bersifat otomatis.** Isi halaman berupa gambar tidak terbaca, sehingga butir 2.3 tentang Z37 masih berupa indikasi.

## 9. Catatan klaim dan bukti

| ID | Klaim | Sumber dan lokasi | Status | Tindakan |
| --- | --- | --- | --- | --- |
| K1 | Terdapat 49 klaim *pending* unik pada Mei 2026: 31 rawat jalan dan 18 rawat inap; rawat inap mencakup 90,8% nilai pengajuan tertunda | Data klaim *pending* Mei 2026, kolom NOSEP, RIRJ, dan BYPENGAJUAN; dihitung ulang 7 Desember 2026 | `TERVERIFIKASI` (cocok dengan `Penyelarasan`) | Dipakai pada I.1 dan III.1 |
| K2 | Ke-31 klaim rawat jalan memiliki satu alasan, yaitu Z37 tidak diinput | Kolom ALASANPENDING | `TERVERIFIKASI` | — |
| K3 | Ke-18 klaim rawat inap berjenis "Konfirmasi kode diagnosa atau prosedur tidak tepat" (11 Console Algoritma, 6 tidak didukung bukti pelayanan, 1 belum sesuai Standar Pelayanan) | Kolom JNSPENDING | `TERVERIFIKASI` | — |
| K4 | Tidak ada alasan yang menyebut kontradiksi CPPT dan resume medis atau ketidaksesuaian urutan waktu | Kolom ALASANPENDING, dibaca seluruhnya | `TERVERIFIKASI` (penafsiran teks alasan) | — |
| K5 | Kata "CPPT" atau "catatan perkembangan" tidak terdapat pada 182 berkas klaim | Lapisan teks PDF di `RSIA-source/RANAP` dan `RSIA-source/RAJAL` | `DIDUKUNG SEBAGIAN` (halaman berupa gambar tidak terbaca) | Dikonfirmasi bersama bagian *Health Data* |
| K6 | Berkas klaim Z37 merupakan kunjungan kontrol, dan persalinannya tercatat pada episode sebelumnya | Lapisan teks 31 berkas: Z48 pada 31 berkas, kata "kontrol" pada 31 berkas, dan kata "persalinan" atau "partus" pada 0 berkas | `BELUM DIVERIFIKASI` | D7 |
| K7 | Pengodean INA-CBG mengambil diagnosis dan tindakan dari resume medis | Kementerian Kesehatan Republik Indonesia (2021, hlm. 23), sudah dirujuk pada I.1 | Dirujuk dari Bab I; halaman tidak dibuka ulang pada penyusunan usulan ini | — |
| K8 | Isi arahan bimbingan pada tabel 2.1 | Transkrip bimbingan 30 November 2026 pada stempel waktu yang disebut | `TERVERIFIKASI` (transkrip dibaca seluruhnya) | — |

## 10. Status penerapan (7 Desember 2026)

Penulis menyetujui penerapan usulan, lalu memutuskan empat hal: definisi temuan yang sama ditulis per butir (D5), M1 tetap berbasis LLM (D6), judul dipertahankan sementara (D8), dan perubahan diterapkan sampai docx dan PDF.

- **Berkas yang diubah:** `bab1/Bab_I_Draft.md`, `bab3/Bab_III_Draft.md`, `bab4/Bab_IV_Draft.md`, `modular/TA1 bab 1.docx`, `modular/TA1 bab 3.docx`, `modular/TA1 bab 4.docx`, kerangka gabungan Bab1-Bab2, gabungan Bab 1–3 dan Bab 1–4 beserta PDF-nya, Gambar III.1, `tools/render_gambar_III_1.py`, dan `tools/build_bab34_docx.py`. Rincian ada di `bab3/Laporan_Audit_Revisi_Bab_III.md`, bagian "Pembaruan: penerapan penyempitan cakupan".
- **Penyesuaian terhadap bagian 5:**
  - Kalimat "kedua komponen memeriksa seluruh butir yang sama" pada I.2 dan I.5 langkah 3 bertentangan dengan P4, sehingga diganti dengan kalimat yang tidak mengunci cakupan aturan.
  - Frasa "kombinasi *union*" pada I.5 langkah 4 ikut diganti.
  - R5 pada Bab IV disesuaikan.
  - Bab III dipadatkan agar tetap 3 halaman: uraian M0, penjelasan notasi UML, dan sel P4 diringkas.
  - Huruf Tabel III.1 kembali 9 pt.
  - Data Mei 2026 dicantumkan sebagai catatan yang ditambatkan pada aktivitas verifikasi di Gambar III.1, bukan pada cabang "[tertunda]", agar tidak menabrak label.
- **Hasil pemeriksaan:**
  - Bab III tetap 3 halaman pada render Word (gabungan hlm. 41–43), dan Bab IV tetap mulai hlm. 44.
  - Istilah lama tidak tersisa di PDF.
  - Linter bahasa melaporkan MEDIUM 0 dan LOW 0.
- **Masih terbuka:**
  - D1–D3 menunggu konfirmasi pembimbing.
  - D4 dan D5 menunggu anggota tim.
  - D7 menunggu data.
  - D8 menunggu pembahasan dengan pembimbing.
  - Ambang *precision* (0,80 dibanding 0,70) belum disepakati.
  - Konsistensi dengan proposal Raihaan dan Abizzar belum dapat diverifikasi.
