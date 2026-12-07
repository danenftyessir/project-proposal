# Bab I — Pendahuluan

> **Status:** `DRAF` · `MENUNGGU KONFIRMASI PEMBIMBING`. Pada 7 Desember 2026, cakupan disempitkan menjadi dukungan CPPT terhadap diagnosis dan tindakan pada resume medis rawat inap, dan mekanisme *union* dipindahkan ke Bab III (dasar, keputusan, dan dampak: `bab1/Usulan_Penyempitan_Cakupan.md`); `modular/TA1 bab 1.docx` dan kerangka gabungan Bab1-Bab2 disunting dengan teks yang sama. Isi `## Naskah` disinkronkan dengan berkas resmi `modular/TA1 bab 1.docx` (dua pertanyaan penelitian) pada 27 November 2026, setelah penyelarasan batas antarbidang dengan usulan anggota tim *Claim Review* (istilah resume medis, yang sejak 30 November 2026 juga dipakai untuk rawat jalan dan IGD tanpa istilah padanan; pengguna pengganti; penyebutan RSIA mitra capstone, evaluasi pada satu versi dokumen, definisi temuan yang sama); catatan: `bab1/Catatan_Revisi_Handoff_Bab_III.md`. Naskah tidak memuat penanda, nomor keputusan/temuan, atau riwayat revisi; riwayat ada di Git dan `memory/`. Daftar pustaka: `bab2/Daftar_Pustaka.md`.

---

## Naskah

## BAB I PENDAHULUAN

## I.1 Latar Belakang

Dalam Jaminan Kesehatan Nasional (JKN), rumah sakit dibayar per kasus menurut tarif Indonesian Case Base Groups (INA-CBG), dan klaimnya diproses Badan Penyelenggara Jaminan Sosial (BPJS) Kesehatan (Susilo dkk., 2025, hlm. 2). Menurut Peraturan Menteri Kesehatan (Permenkes) Nomor 26 Tahun 2021 tentang Pedoman INA-CBG dalam Pelaksanaan Jaminan Kesehatan, pengodean menentukan besar biaya yang dibayarkan, dan datanya diambil dari diagnosis serta tindakan dalam resume medis (Kementerian Kesehatan Republik Indonesia, 2021, hlm. 23). Permenkes Nomor 24 Tahun 2022 tentang Rekam Medis juga mensyaratkan data klaim sesuai dengan rekam medis (Kementerian Kesehatan Republik Indonesia, 2022b, Pasal 19).

Permenkes 24/2022 mengharuskan catatan perkembangan pasien dari beberapa tenaga kesehatan diisi secara terintegrasi menurut urutan waktu pelayanan (Kementerian Kesehatan Republik Indonesia, 2022b, hlm. 7–8). Keputusan Menteri Kesehatan (KMK) Nomor HK.01.07/MENKES/1596/2024 tentang Standar Akreditasi Rumah Sakit menyebutnya catatan perkembangan pasien terintegrasi (CPPT) dan menetapkan bahwa CPPT direviu dan diverifikasi setiap hari oleh Dokter Penanggung Jawab Pelayanan (DPJP) (Kementerian Kesehatan Republik Indonesia, 2024, hlm. 215, 266–267). Pada akhir rawat inap, DPJP membuat ringkasan pasien pulang yang salinannya diberikan antara lain kepada penjamin (Kementerian Kesehatan Republik Indonesia, 2024, hlm. 218–219). Penelitian ini menyebut ringkasan tersebut resume medis. Istilah yang sama dipakai untuk resume medis pada rawat jalan dan instalasi gawat darurat (IGD).

Tangkapan layar sistem informasi manajemen rumah sakit (SIMRS) di rumah sakit ibu dan anak (RSIA) yang menjadi mitra capstone menunjukkan entri CPPT bertanggal dan berwaktu serta resume medis yang memuat nomor rawat dan nomor rekam medis. Kedua dokumen dapat dikaitkan dalam satu episode, tetapi tampilan itu belum membuktikan bahwa pasangan dokumen dan riwayat versinya tersedia untuk seluruh episode.

Regulasi mengatur tiga mekanisme pemeriksaan dengan sasaran berbeda. Klarifikasi koder kepada dokter menangani masalah pengodean, sedangkan verifikasi BPJS memeriksa kelengkapan berkas dan kesesuaian kode ICD-10 dan ICD-9-CM. Pengkajian rekam medis menilai mutu rekam medis, termasuk kesesuaian isinya, secara berkala berdasarkan sampel (Kementerian Kesehatan Republik Indonesia, 2021, hlm. 8–9; Kementerian Kesehatan Republik Indonesia, 2024, hlm. 167–168). Prosedur internal RSIA mitra capstone tidak dapat disimpulkan dari ketentuan tersebut.

Pada Mei 2026, RSIA mitra capstone mencatat 49 klaim *pending*. Sebanyak 31 klaim rawat jalan tertunda karena satu alasan, yaitu diagnosis sekunder Z37 tidak diinput. Ke-18 klaim rawat inap, yang mencakup 90,8% nilai klaim tertunda, ditandai verifikator sebagai kode diagnosis atau prosedur yang tidak tepat; enam di antaranya dinilai tidak didukung bukti pelayanan. Permenkes 26/2021 serta Simbolon dan Gani (2023, hlm. 72–73, 77) mengaitkan klaim *pending* dengan masalah pengodean, berkas yang tidak lengkap, dan perbedaan penegakan diagnosis, tetapi tidak menunjukkan secara langsung bahwa ketidaksesuaian CPPT dan resume medis menjadi penyebabnya. Karena itu, penelitian ini tidak mengasumsikan hubungan sebab-akibat tersebut.

Tidak setiap perbedaan antara CPPT dan resume medis merupakan kesalahan. Diagnosis sekunder, misalnya, dapat muncul selama perawatan, sedangkan diagnosis utama baru ditegakkan pada akhir episode (Kementerian Kesehatan Republik Indonesia, 2021, hlm. 23). Karena pengodean mengambil diagnosis dan tindakan dari resume medis, penelitian ini memeriksa apakah setiap diagnosis dan tindakan pada resume medis didukung oleh CPPT dalam episode yang sama. Diagnosis atau tindakan dinilai tidak didukung apabila CPPT tidak memuat dasarnya atau menyatakan sebaliknya. Dasar tersebut dapat berupa temuan klinis, hasil pemeriksaan yang dicatat, atau indikasi. Diagnosis yang baru ditegakkan pada akhir episode tetap dinilai didukung apabila dasarnya tercatat di CPPT.

Di antara penelitian yang dikaji pada Bab II, belum ada yang menguji pemeriksaan kesesuaian CPPT dan resume medis dalam satu episode sebelum pengajuan klaim, khususnya pada teks klinis berbahasa Indonesia. Kombinasi pemeriksaan berbasis aturan dengan AI/NLP berbasis RAG untuk tugas ini, termasuk penyajian alasan dan rujukan buktinya, juga masih perlu dievaluasi.

Capstone mengembangkan dua komponen pemeriksaan, yaitu pemeriksaan berbasis aturan (*rule-based*) dan pemeriksaan kecerdasan artifisial serta pemrosesan bahasa alami (AI/NLP) berbasis *retrieval-augmented generation* (RAG). Keluaran keduanya digabungkan untuk evaluasi, dan keunggulan kombinasi tidak diasumsikan sebelum pengujian. Penelitian individual ini membangun komponen AI/NLP dan mengevaluasi kombinasi tersebut dari ketepatan deteksi serta kejelasan alasan dan rujukan temuannya.

## I.2 Rumusan Masalah

Persoalan utama penelitian ini adalah bagaimana memeriksa secara sistematis apakah diagnosis dan tindakan pada resume medis didukung oleh CPPT dalam satu episode rawat inap. Pemeriksaan perlu membedakan diagnosis atau tindakan yang tidak memiliki dasar di CPPT dari diagnosis atau tindakan yang dasarnya dicatat dengan istilah, singkatan, atau waktu yang berbeda. Selain mendeteksi ketidaksesuaian, hasil pemeriksaan juga perlu menyajikan alasan dan rujukan bukti yang dapat ditelusuri.

Penelitian ini menggunakan dua komponen pemeriksaan, yaitu pemeriksaan berbasis aturan (*rule-based*) dan pemeriksaan kecerdasan artifisial serta pemrosesan bahasa alami (AI/NLP) berbasis *retrieval-augmented generation* (RAG). Kedua komponen memeriksa diagnosis dan tindakan pada pasangan CPPT dan resume medis yang sama, lalu keluaran keduanya digabungkan untuk setiap versi dokumen. Evaluasi dilakukan dengan membandingkan hasil kombinasi terhadap masing-masing komponen pada data uji dan label acuan yang sama. Pengukuran utama dilakukan sebelum rekonsiliasi temuan pada bagian capstone anggota lain.

Berdasarkan persoalan tersebut, penelitian ini memiliki dua pertanyaan penelitian berikut.

1. Bagaimana kemampuan kombinasi pemeriksaan *rule-based* dan AI/NLP berbasis RAG dalam mendeteksi diagnosis dan tindakan pada resume medis yang tidak didukung CPPT pada episode rawat inap kasus kebidanan dan anak di RSIA mitra capstone, ditinjau dari pencapaian *precision* dan *recall* masing-masing sekurang-kurangnya 0,80 serta nilai kedua metrik yang lebih tinggi daripada hasil masing-masing komponen pada data uji dan label acuan yang sama?
2. Bagaimana kejelasan alasan dan rujukan pada temuan hasil kombinasi pemeriksaan dinilai berdasarkan proporsi penilaian dengan skor 4 atau 5, yaitu sekurang-kurangnya 80%, oleh tenaga ahli dan pengguna pengganti secara terpisah?

## I.3 Tujuan dan Ukuran Keberhasilan Pencapaian

Tujuan utama penelitian ini adalah membangun dan mengevaluasi komponen analisis semantik untuk membentuk temuan diagnosis dan tindakan pada resume medis yang tidak didukung CPPT dalam satu episode rawat inap, serta mengevaluasi ketepatan deteksi dan kejelasan alasan maupun rujukan dari kombinasi pemeriksaan berbasis aturan dan AI/NLP berbasis RAG.

Tujuan khusus penelitian ini adalah sebagai berikut.

1. Menyusun dan menerapkan definisi operasional dukungan CPPT terhadap diagnosis dan tindakan pada resume medis.
2. Membangun komponen AI/NLP berbasis RAG untuk menghasilkan temuan yang memuat alasan, rujukan, dan lokasi bukti.
3. Menggabungkan keluaran pemeriksaan *rule-based* dan AI/NLP berbasis RAG.
4. Mengevaluasi precision dan recall kombinasi serta masing-masing komponen terhadap label acuan tenaga ahli.
5. Mengevaluasi kejelasan alasan dan rujukan temuan melalui penilaian tenaga ahli dan pengguna pengganti.

Ukuran keberhasilan penelitian terdiri atas dua ukuran utama dan satu ukuran pendamping sebagai berikut.

1. Kombinasi memenuhi ukuran keberhasilan apabila precision dan recall masing-masing mencapai sekurang-kurangnya 0,80 serta lebih tinggi daripada hasil masing-masing komponen. Keunggulan dinilai melalui estimasi selisih positif dengan batas bawah interval kepercayaan 95% di atas nol menggunakan *paired cluster bootstrap.*
2. Ukuran keberhasilan terpenuhi apabila sekurang-kurangnya 80% penilaian pada masing-masing dimensi memperoleh skor 4 atau 5. Penilaian dilakukan secara terpisah untuk kelompok tenaga ahli dan pengguna pengganti.
3. Kesepakatan antarpenilai sebagai ukuran pendamping. Kesepakatan label kategorikal dilaporkan menggunakan Krippendorff’s alpha nominal, sedangkan kesepakatan skor kejelasan dilaporkan menggunakan Krippendorff’s alpha ordinal.

Hasil dinyatakan tidak apabila pengukuran dapat dilakukan secara sah tetapi kriteria keberhasilan tidak terpenuhi. Hasil dinyatakan tidak dapat dinilai apabila data atau penilaian tidak memungkinkan penghitungan yang sah.

Ambang dan prosedur evaluasi merupakan rancangan operasional penelitian, bukan standar klinis. Jumlah minimum data, susunan penilai, instrumen, dan prosedur analisis ditetapkan sebelum pengujian dan penilaian dilakukan.

## I.4 Batasan Masalah

Penelitian ini memiliki batasan kajian sebagai berikut.

1. Penelitian memeriksa apakah diagnosis (utama dan sekunder) dan tindakan pada resume medis didukung oleh CPPT dalam satu episode rawat inap. Informasi lain pada CPPT, seperti riwayat alergi, obat, dan tanda vital, dipakai sebagai bukti pendukung.
2. Penelitian dibatasi pada episode rawat inap kasus kebidanan dan anak di RSIA mitra capstone.
3. Dokumen masukan hanya mencakup CPPT dan resume medis. Dokumen pendukung terpisah, seperti hasil laboratorium, partograf, bukti pemberian cairan, dan hasil pemeriksaan susulan, tidak termasuk dalam pemeriksaan. Dengan demikian, dukungan terhadap diagnosis dan tindakan dinilai hanya berdasarkan isi CPPT.
4. Satu episode rawat inap menjadi unit sampling sesuai ketentuan INA-CBG dalam Permenkes 26/2021, termasuk pelayanan yang menjadi bagian dari episode tersebut.
5. Unit evaluasi precision dan recall adalah temuan ketidaksesuaian, bukan episode. Satu episode dapat menghasilkan beberapa temuan. Episode ibu dan bayi dihitung secara terpisah, tetapi ditempatkan pada partisi data yang sama apabila keduanya dapat ditautkan.
6. Penelitian membandingkan CPPT sepanjang episode dengan versi terakhir resume medis yang dapat dibuktikan tersedia sebelum pengajuan klaim. Apabila bukti waktu atau snapshot prapengajuan tidak tersedia, keterbatasan tersebut dilaporkan dan dokumen tidak otomatis dianggap merepresentasikan kondisi prapengajuan.
7. Penelitian mengevaluasi tiga konfigurasi, yaitu *rule-based*, AI/NLP berbasis RAG, dan kombinasi keduanya, pada satu versi dokumen per episode. Pengukuran dilakukan sebelum rekonsiliasi pada bagian capstone anggota lain. Pengaturan pemicu pemeriksaan pada sistem yang berjalan, rekonsiliasi antarpemeriksaan dan antarversi, serta tindak lanjut temuan tidak termasuk evaluasi individual.
8. Penelitian tidak membandingkan sistem dengan pemeriksaan manual, serta tidak mengukur perubahan klaim pending, kecepatan kerja koder, hasil klinis, atau dampak terhadap keputusan pelayanan. Keluaran sistem merupakan temuan untuk ditinjau, bukan keputusan klinis atau pengodean otomatis.
9. Kesimpulan penelitian dibatasi pada data, episode rawat inap kasus kebidanan dan anak, dokumen, definisi ketidaksesuaian, serta konfigurasi yang diuji di RSIA mitra capstone. Hasilnya tidak secara langsung digeneralisasikan ke rumah sakit atau jenis pelayanan lain.

## I.5 Metodologi

Penelitian ini dilaksanakan melalui lima tahap, yaitu penyiapan data, pelabelan oleh tenaga ahli, pembangunan pemeriksaan, pengujian deteksi, serta penilaian kejelasan dan penyusunan jawaban penelitian.

1. Data CPPT dan resume medis diperoleh dari RSIA mitra capstone, kemudian dipasangkan berdasarkan episode pelayanan. Dokumen yang digunakan dideidentifikasi dan diperiksa kelengkapan serta kecukupannya. Data selanjutnya dibagi menjadi data pengembangan dan data uji pada tingkat pasien untuk mencegah kebocoran data. Episode ibu dan bayi yang dapat ditautkan ditempatkan pada partisi yang sama. Pemilihan data uji dilakukan secara acak menggunakan fixed seed yang dicatat.
2. Dua tenaga ahli secara independen menilai setiap diagnosis dan tindakan pada resume medis data uji sebagai didukung atau tidak didukung CPPT. Setiap label tidak didukung mencakup episode, diagnosis atau tindakan yang dipersoalkan, alasan, dan bukti pendukung. Perbedaan penilaian diselesaikan oleh tenaga ahli ketiga melalui adjudikasi. Kesepakatan awal antarpenilai dihitung menggunakan Krippendorff’s alpha nominal.
3. Penulis membangun pemeriksaan rule-based dan AI/NLP berbasis RAG menggunakan data pengembangan. Kedua komponen memeriksa butir diagnosis dan tindakan pada resume medis; cakupan aturan *rule-based* dijelaskan pada subbab III.2.1. Keluaran masing-masing komponen memuat butir diagnosis atau tindakan yang dipersoalkan, alasan, rujukan, dan lokasi bukti. Pada versi dokumen yang sama, hasil keduanya kemudian digabungkan. Dua temuan dianggap sama apabila menunjuk butir diagnosis atau tindakan yang sama pada isian dan revisi resume medis yang sama. Sebelum pengujian, konfigurasi sistem, model, aturan, prompt, dan parameter retrieval dibekukan. Tahap ini dapat berjalan bersamaan dengan tahap 2 karena kedua tahap memakai partisi data yang berbeda, dan isi label acuan tidak dibuka penulis sebelum konfigurasi dibekukan.
4. Ketiga konfigurasi, yaitu *rule-based*, AI/NLP berbasis RAG, dan kombinasi keduanya, diuji menggunakan data dan label acuan yang sama. Temuan sistem dicocokkan dengan label acuan secara satu-ke-satu untuk memperoleh nilai *true positive*, *false positive*, dan *false negative*. Selanjutnya, *precision* dan *recall* dihitung menggunakan agregasi mikro. Perbandingan antarkonfigurasi dilengkapi interval kepercayaan 95% menggunakan *paired cluster bootstrap* dengan pasien sebagai unit pengelompokan. Temuan di luar definisi ketidaksesuaian penelitian dilaporkan terpisah.
5. Temuan unik dari hasil kombinasi dinilai oleh tenaga ahli dan pengguna pengganti untuk mengukur kejelasan alasan serta rujukannya menggunakan skala 1–5. Hasil penilaian dihitung berdasarkan proporsi skor 4 dan 5, sedangkan kesepakatan antarpenilai dilaporkan menggunakan Krippendorff’s alpha ordinal. Hasil pengujian deteksi dan penilaian kejelasan kemudian dibandingkan dengan ukuran keberhasilan untuk menjawab kedua pertanyaan penelitian.

Apabila data atau dokumen tidak memungkinkan evaluasi dilakukan secara sah, hasil dilaporkan sebagai tidak dapat dinilai. Keterbatasan ketersediaan data, versi dokumen, dan penilai juga dicatat dalam hasil penelitian.
