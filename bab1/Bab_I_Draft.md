# Bab I — Pendahuluan

> **Status:** `DRAF`. Isi `## Naskah` disinkronkan dengan berkas resmi `modular/TA1 bab 1.docx` (dua pertanyaan penelitian) pada 27 November 2026, setelah penyelarasan batas antarbidang dengan usulan anggota tim *Claim Review* (istilah resume medis, yang sejak 30 November 2026 juga dipakai untuk rawat jalan dan IGD tanpa istilah padanan; pengguna pengganti; penyebutan RSIA mitra capstone, evaluasi pada satu versi dokumen, definisi temuan yang sama); catatan: `bab1/Catatan_Revisi_Handoff_Bab_III.md`. Naskah tidak memuat penanda, nomor keputusan/temuan, atau riwayat revisi; riwayat ada di Git dan `memory/`. Daftar pustaka: `bab2/Daftar_Pustaka.md`.

---

## Naskah

## BAB I PENDAHULUAN

## I.1 Latar Belakang

Dalam Jaminan Kesehatan Nasional (JKN), rumah sakit dibayar per kasus menurut tarif Indonesian Case Base Groups (INA-CBG), dan klaimnya diproses Badan Penyelenggara Jaminan Sosial (BPJS) Kesehatan (Susilo dkk., 2025, hlm. 2). Menurut Peraturan Menteri Kesehatan (Permenkes) Nomor 26 Tahun 2021 tentang Pedoman INA-CBG dalam Pelaksanaan Jaminan Kesehatan, pengodean menentukan besar biaya yang dibayarkan, dan datanya diambil dari diagnosis serta tindakan dalam resume medis (Kementerian Kesehatan Republik Indonesia, 2021, hlm. 23). Permenkes Nomor 24 Tahun 2022 tentang Rekam Medis juga mensyaratkan data klaim sesuai dengan rekam medis (Kementerian Kesehatan Republik Indonesia, 2022b, Pasal 19).

Permenkes 24/2022 mengharuskan catatan perkembangan pasien dari beberapa tenaga kesehatan diisi secara terintegrasi menurut urutan waktu pelayanan (Kementerian Kesehatan Republik Indonesia, 2022b, hlm. 7–8). Keputusan Menteri Kesehatan (KMK) Nomor HK.01.07/MENKES/1596/2024 tentang Standar Akreditasi Rumah Sakit menyebutnya catatan perkembangan pasien terintegrasi (CPPT) dan menetapkan bahwa CPPT direviu dan diverifikasi setiap hari oleh Dokter Penanggung Jawab Pelayanan (DPJP) (Kementerian Kesehatan Republik Indonesia, 2024, hlm. 215, 266–267). Pada akhir rawat inap, DPJP membuat ringkasan pasien pulang yang salinannya diberikan antara lain kepada penjamin (Kementerian Kesehatan Republik Indonesia, 2024, hlm. 218–219). Penelitian ini menyebut ringkasan tersebut resume medis. Istilah yang sama dipakai untuk resume medis pada rawat jalan dan instalasi gawat darurat (IGD).

Tangkapan layar sistem informasi manajemen rumah sakit (SIMRS) di rumah sakit ibu dan anak (RSIA) yang menjadi mitra capstone menunjukkan entri CPPT bertanggal dan berwaktu serta resume medis yang memuat nomor rawat dan nomor rekam medis. Kedua dokumen dapat dikaitkan dalam satu episode, tetapi tampilan itu belum membuktikan bahwa pasangan dokumen dan riwayat versinya tersedia untuk seluruh episode.

Regulasi mengatur tiga mekanisme pemeriksaan dengan sasaran berbeda. Klarifikasi koder kepada dokter menangani masalah pengodean, sedangkan verifikasi BPJS memeriksa kelengkapan berkas dan kesesuaian kode ICD-10 dan ICD-9-CM. Pengkajian rekam medis menilai mutu rekam medis, termasuk kesesuaian isinya, secara berkala berdasarkan sampel (Kementerian Kesehatan Republik Indonesia, 2021, hlm. 8–9; Kementerian Kesehatan Republik Indonesia, 2024, hlm. 167–168). Prosedur internal RSIA mitra capstone tidak dapat disimpulkan dari ketentuan tersebut.

Data klaim *pending* Mei 2026 menunjukkan alasan yang beragam, antara lain diagnosis yang tidak diinput, konfirmasi indikasi klinis, kelengkapan dokumen pendukung, dan ketepatan pengodean. Permenkes 26/2021 serta Simbolon dan Gani (2023, hlm. 72–73, 77) mengaitkan klaim *pending* dengan masalah pengodean, berkas yang tidak lengkap, dan perbedaan penegakan diagnosis, tetapi tidak menunjukkan secara langsung bahwa ketidaksesuaian CPPT dan resume medis menjadi penyebabnya. Karena itu, penelitian ini tidak mengasumsikan hubungan sebab-akibat tersebut.

Tidak setiap perbedaan antara CPPT dan resume medis merupakan kesalahan. Diagnosis sekunder, misalnya, dapat muncul selama perawatan, sedangkan diagnosis utama baru ditegakkan pada akhir episode (Kementerian Kesehatan Republik Indonesia, 2021, hlm. 23). Perbedaan yang dapat dijelaskan oleh perkembangan kondisi klinis tidak otomatis dikategorikan sebagai ketidaksesuaian. Penelitian ini memakai empat kategori ketidaksesuaian:

1. *Omission*, yaitu informasi relevan pada satu dokumen tidak ditemukan pada dokumen pembanding.
2. *Contradiction*, yaitu informasi pada kedua dokumen saling bertentangan.
3. *Unsupported addition*, yaitu informasi pada satu dokumen yang tidak memperoleh dukungan dari dokumen pembanding dalam batas kajian.
4. *Contextual/temporal mismatch*, yaitu perbedaan yang perlu ditelaah berdasarkan konteks klinis atau urutan waktu dokumentasi.

Di antara penelitian yang dikaji pada Bab II, belum ada yang menguji pemeriksaan kesesuaian CPPT dan resume medis dalam satu episode sebelum pengajuan klaim, khususnya pada teks klinis berbahasa Indonesia. Kombinasi pemeriksaan berbasis aturan dengan AI/NLP berbasis RAG untuk tugas ini, termasuk penyajian alasan dan rujukan buktinya, juga masih perlu dievaluasi.

Capstone mengembangkan dua komponen pemeriksaan untuk keempat kategori tersebut, yaitu pemeriksaan berbasis aturan (*rule-based*) dan pemeriksaan kecerdasan artifisial serta pemrosesan bahasa alami (AI/NLP) berbasis *retrieval-augmented generation* (RAG). Untuk evaluasi, keluaran keduanya pada versi dokumen yang sama disatukan dengan mekanisme *union* lalu dideduplikasi. Penggabungan ini tidak menurunkan *recall* dibandingkan komponen terbaik, tetapi dapat menurunkan *precision*, sehingga keunggulan kombinasi tidak diasumsikan sebelum pengujian. Penelitian individual ini membangun komponen AI/NLP dan mengevaluasi kombinasi tersebut dari ketepatan deteksi serta kejelasan alasan dan rujukan temuannya.

## I.2 Rumusan Masalah

Persoalan utama penelitian ini adalah bagaimana menilai kesesuaian informasi klinis antara catatan perkembangan pasien terintegrasi (CPPT) dan resume medis dalam satu episode secara sistematis. Pemeriksaan perlu membedakan ketidaksesuaian yang bermakna dari perbedaan yang dapat dijelaskan oleh konteks klinis atau urutan waktu pencatatan. Selain mendeteksi ketidaksesuaian, hasil pemeriksaan juga perlu menyajikan alasan dan rujukan bukti yang dapat ditelusuri.

Penelitian ini menggunakan dua komponen pemeriksaan, yaitu pemeriksaan berbasis aturan (*rule-based*) dan pemeriksaan kecerdasan artifisial serta pemrosesan bahasa alami (AI/NLP) berbasis *retrieval-augmented generation* (RAG). Kedua komponen diarahkan pada taksonomi ketidaksesuaian yang sama. Pada versi dokumen yang sama, keluaran keduanya digabungkan menggunakan mekanisme *union* lalu dideduplikasi. Evaluasi dilakukan dengan membandingkan hasil kombinasi terhadap masing-masing komponen pada data uji dan label acuan yang sama. Pengukuran utama dilakukan sebelum rekonsiliasi temuan pada bagian capstone anggota lain.

Berdasarkan persoalan tersebut, penelitian ini memiliki dua pertanyaan penelitian berikut. Keduanya dijawab secara terpisah untuk rawat inap dan rawat jalan. Evaluasi rawat jalan hanya dilakukan apabila CPPT dan resume medisnya tersedia serta memadai untuk diperiksa.

1. Bagaimana kemampuan kombinasi pemeriksaan *rule-based* dan AI/NLP berbasis RAG dalam mendeteksi ketidaksesuaian antara CPPT dan resume medis pada kasus kebidanan dan anak di RSIA mitra capstone, ditinjau dari pencapaian *precision* dan *recall* masing-masing sekurang-kurangnya 0,80 serta nilai kedua metrik yang lebih tinggi daripada hasil masing-masing komponen pada data uji dan label acuan yang sama?
2. Bagaimana kejelasan alasan dan rujukan pada temuan hasil kombinasi pemeriksaan dinilai berdasarkan proporsi penilaian dengan skor 4 atau 5, yaitu sekurang-kurangnya 80%, oleh tenaga ahli dan pengguna pengganti secara terpisah untuk setiap jenis perawatan?

## I.3 Tujuan dan Ukuran Keberhasilan Pencapaian

Tujuan utama penelitian ini adalah membangun dan mengevaluasi komponen analisis semantik untuk membentuk temuan ketidaksesuaian antara CPPT dan resume medis dalam satu episode, serta mengevaluasi ketepatan deteksi dan kejelasan alasan maupun rujukan dari kombinasi pemeriksaan berbasis aturan dan AI/NLP berbasis RAG.

Tujuan khusus penelitian ini adalah sebagai berikut.

1. Menyusun dan menerapkan taksonomi operasional ketidaksesuaian yang mencakup omission, contradiction, unsupported addition, dan contextual/temporal mismatch.
2. Membangun komponen AI/NLP berbasis RAG untuk menghasilkan temuan yang memuat alasan, rujukan, dan lokasi bukti.
3. Menggabungkan keluaran pemeriksaan rule-based dan AI/NLP berbasis RAG melalui mekanisme union dan deduplikasi.
4. Mengevaluasi precision dan recall kombinasi serta masing-masing komponen terhadap label acuan tenaga ahli.
5. Mengevaluasi kejelasan alasan dan rujukan temuan melalui penilaian tenaga ahli dan pengguna pengganti.

Ukuran keberhasilan penelitian terdiri atas dua ukuran utama dan satu ukuran pendamping sebagai berikut.

1. Kombinasi memenuhi ukuran keberhasilan apabila precision dan recall masing-masing mencapai sekurang-kurangnya 0,80 serta lebih tinggi daripada hasil masing-masing komponen. Keunggulan dinilai melalui estimasi selisih positif dengan batas bawah interval kepercayaan 95% di atas nol menggunakan *paired cluster bootstrap.*
2. Ukuran keberhasilan terpenuhi apabila sekurang-kurangnya 80% penilaian pada masing-masing dimensi memperoleh skor 4 atau 5. Penilaian dilakukan secara terpisah untuk kelompok tenaga ahli dan pengguna pengganti.
3. Kesepakatan antarpenilai sebagai ukuran pendamping. Kesepakatan label kategorikal dilaporkan menggunakan Krippendorff’s alpha nominal, sedangkan kesepakatan skor kejelasan dilaporkan menggunakan Krippendorff’s alpha ordinal.

Kedua ukuran keberhasilan utama dilaporkan secara terpisah untuk rawat inap dan rawat jalan. Hasil dinyatakan tidak apabila pengukuran dapat dilakukan secara sah tetapi kriteria keberhasilan tidak terpenuhi. Hasil dinyatakan tidak dapat dinilai apabila data atau penilaian tidak memungkinkan penghitungan yang sah.

Ambang dan prosedur evaluasi merupakan rancangan operasional penelitian, bukan standar klinis. Jumlah minimum data, susunan penilai, instrumen, dan prosedur analisis ditetapkan sebelum pengujian dan penilaian dilakukan.

## I.4 Batasan Masalah

Penelitian ini memiliki batasan kajian sebagai berikut.

1. Penelitian memeriksa kesesuaian informasi klinis antara CPPT dan resume medis dalam satu episode rawat inap, rawat jalan, atau IGD.
2. Penelitian dibatasi pada kasus kebidanan dan anak di RSIA mitra capstone, meliputi rawat inap, poli kebidanan dan kandungan, poli anak, serta episode IGD yang relevan.
3. Dokumen masukan hanya mencakup CPPT dan resume medis. Dokumen pendukung terpisah, seperti hasil laboratorium, partograf, bukti pemberian cairan, dan hasil pemeriksaan susulan, tidak termasuk dalam pemeriksaan. Dengan demikian, unsupported addition dinilai berdasarkan informasi dalam pasangan dokumen yang diteliti.
4. Satu episode pelayanan menjadi unit sampling sesuai ketentuan INA-CBG dalam Permenkes 26/2021. Episode rawat inap mencakup pelayanan yang menjadi bagian dari episode tersebut, sedangkan rawat jalan mencakup pelayanan dalam satu rangkaian kunjungan pada hari yang sama sesuai ketentuan yang berlaku.
5. Unit evaluasi precision dan recall adalah temuan ketidaksesuaian, bukan episode. Satu episode dapat menghasilkan beberapa temuan. Episode ibu dan bayi dihitung secara terpisah, tetapi ditempatkan pada partisi data yang sama apabila keduanya dapat ditautkan.
6. Penelitian membandingkan CPPT sepanjang episode dengan versi terakhir resume medis yang dapat dibuktikan tersedia sebelum pengajuan klaim. Apabila bukti waktu atau snapshot prapengajuan tidak tersedia, keterbatasan tersebut dilaporkan dan dokumen tidak otomatis dianggap merepresentasikan kondisi prapengajuan.
7. Penelitian mengevaluasi tiga konfigurasi, yaitu *rule-based*, AI/NLP berbasis RAG, dan kombinasi *union* lalu deduplikasi, pada satu versi dokumen per episode. Pengukuran dilakukan sebelum rekonsiliasi pada bagian capstone anggota lain. Pengaturan pemicu pemeriksaan pada sistem yang berjalan, rekonsiliasi antarpemeriksaan dan antarversi, serta tindak lanjut temuan tidak termasuk evaluasi individual.
8. Penelitian tidak membandingkan sistem dengan pemeriksaan manual, serta tidak mengukur perubahan klaim pending, kecepatan kerja koder, hasil klinis, atau dampak terhadap keputusan pelayanan. Keluaran sistem merupakan temuan untuk ditinjau, bukan keputusan klinis atau pengodean otomatis.
9. Kesimpulan penelitian dibatasi pada data, kasus kebidanan dan anak, dokumen, taksonomi, serta konfigurasi yang diuji di RSIA mitra capstone. Hasilnya tidak secara langsung digeneralisasikan ke rumah sakit atau jenis pelayanan lain.

## I.5 Metodologi

Penelitian ini dilaksanakan melalui lima tahap, yaitu penyiapan data, pelabelan oleh tenaga ahli, pembangunan pemeriksaan, pengujian deteksi, serta penilaian kejelasan dan penyusunan jawaban penelitian.

1. Data CPPT dan resume medis diperoleh dari RSIA mitra capstone, kemudian dipasangkan berdasarkan episode pelayanan. Dokumen yang digunakan dideidentifikasi dan diperiksa kelengkapan serta kecukupannya. Data selanjutnya dibagi menjadi data pengembangan dan data uji pada tingkat pasien untuk mencegah kebocoran data. Episode ibu dan bayi yang dapat ditautkan ditempatkan pada partisi yang sama. Pemilihan data uji dilakukan secara acak menggunakan fixed seed yang dicatat.
2. Dua tenaga ahli melakukan pelabelan secara independen terhadap dokumen pada data uji berdasarkan empat kategori ketidaksesuaian yang telah ditetapkan. Setiap temuan mencakup episode, objek informasi, kategori, konteks kejadian, dan bukti pendukung. Perbedaan penilaian diselesaikan oleh tenaga ahli ketiga melalui adjudikasi. Kesepakatan awal antarpenilai dihitung menggunakan Krippendorff’s alpha nominal.
3. Penulis membangun pemeriksaan rule-based dan AI/NLP berbasis RAG menggunakan data pengembangan. Kedua komponen diarahkan untuk memeriksa seluruh kategori ketidaksesuaian yang sama. Keluaran masing-masing komponen memuat kategori, alasan, rujukan, dan lokasi bukti. Pada versi dokumen yang sama, hasil keduanya kemudian digabungkan menggunakan mekanisme *union* lalu dideduplikasi. Dua temuan dianggap sama apabila kategori, kriteria taksonomi, dan objek informasinya sama serta lokasi buktinya beririsan pada isian dan revisi yang sama. Sebelum pengujian, konfigurasi sistem, model, aturan, prompt, dan parameter retrieval dibekukan. Tahap ini dapat berjalan bersamaan dengan tahap 2 karena kedua tahap memakai partisi data yang berbeda, dan isi label acuan tidak dibuka penulis sebelum konfigurasi dibekukan.
4. Ketiga konfigurasi, yaitu *rule-based*, AI/NLP berbasis RAG, dan kombinasi *union*, diuji menggunakan data dan label acuan yang sama. Temuan sistem dicocokkan dengan label acuan secara satu-ke-satu untuk memperoleh nilai *true positive*, *false positive*, dan *false negative*. Selanjutnya, *precision* dan *recall* dihitung menggunakan agregasi mikro secara terpisah untuk rawat inap dan rawat jalan. Perbandingan antarkonfigurasi dilengkapi interval kepercayaan 95% menggunakan *paired cluster bootstrap* dengan pasien sebagai unit pengelompokan. Temuan di luar taksonomi penelitian dilaporkan terpisah.
5. Temuan unik dari hasil kombinasi dinilai oleh tenaga ahli dan pengguna pengganti untuk mengukur kejelasan alasan serta rujukannya menggunakan skala 1–5. Hasil penilaian dihitung berdasarkan proporsi skor 4 dan 5, sedangkan kesepakatan antarpenilai dilaporkan menggunakan Krippendorff’s alpha ordinal. Hasil pengujian deteksi dan penilaian kejelasan kemudian dibandingkan dengan ukuran keberhasilan untuk menjawab kedua pertanyaan penelitian secara terpisah pada rawat inap dan rawat jalan.

Apabila data atau dokumen tidak memungkinkan evaluasi dilakukan secara sah, hasil dilaporkan sebagai tidak dapat dinilai. Keterbatasan ketersediaan data, versi dokumen, dan penilai juga dicatat dalam hasil penelitian.
