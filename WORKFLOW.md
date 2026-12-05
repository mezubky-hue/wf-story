# Workflow Novel: Premis hingga Publikasi

Workflow ini dirancang untuk penulis yang bekerja sendiri, editor, dan agen AI. Terapkan secara iteratif: revisi tahap sebelumnya diperbolehkan, tetapi dampaknya pada outline, kanon, bab, dan materi publikasi harus ditinjau.

## Siklus kerja

**Intake → Ideasi dan pilihan penulis → Story bible → Outline → Draf → Revisi → Validasi → Paket publikasi**

## Struktur dan identitas proyek

Setiap cerita memiliki folder mandiri di `stories/YYYYMMDD-HHmmss-slug/` dengan timestamp UTC. Jangan pernah menggabungkan artefak dua cerita dalam satu folder.

```text
stories/YYYYMMDD-HHmmss-slug/
├── 00-project.md
├── 01-brief.md
├── 02-idea-bank.md
├── 03-decision-log.md
├── idea-batches/
│   └── batch-01.md
├── 04-story-bible.md       # dibuat setelah arah/ide dipilih
├── 05-outline.md           # dibuat setelah story bible
├── chapters/               # satu berkas per bab/segmen
├── editorial/
│   ├── continuity-ledger.md
│   ├── issue-log.md
│   └── reports/
└── publishing/
    └── package.md
```

Salin starter dari `templates/` sesuai tahap; jangan buat file kosong hanya untuk melengkapi struktur. `02-idea-bank.md` adalah indeks ringkas, sedangkan rincian skor dan konsep berada di file batch. Catat keputusan penulis di `03-decision-log.md` dan masalah yang masih terbuka di issue log.

Untuk permintaan lanjutan tanpa nama folder/ID proyek, periksa proyek yang ada. Lanjutkan hanya bila ada tepat satu proyek yang jelas cocok; jika lebih dari satu, minta penulis menentukan. Permintaan eksplisit untuk cerita baru selalu membuat folder baru. Jangan memilih berdasarkan timestamp terbaru.

Gunakan status proyek berikut di issue log atau ringkasan kerja:

- `belum mulai`
- `berjalan`
- `menunggu keputusan penulis`
- `lulus gerbang`
- `perlu revisi`

Jangan menandai tahap `lulus gerbang` jika artefak atau kriteria penerimaannya belum diperiksa. Pengecualian hanya boleh atas persetujuan penulis dan dicatat sebagai risiko.

## Tahap 0 — Intake premis dan batas kreatif

**Masukan:** premis, ide, atau bahan dari penulis. Brief boleh belum lengkap.

**Tindakan:**

1. Pastikan apakah ini proyek baru atau lanjutan. Untuk proyek baru, buat folder unik berdasarkan timestamp UTC dan salin [`templates/PROJECT-METADATA.md`](templates/PROJECT-METADATA.md), [`templates/PROJECT-BRIEF.md`](templates/PROJECT-BRIEF.md), [`templates/IDEA-BANK.md`](templates/IDEA-BANK.md), dan [`templates/DECISION-LOG.md`](templates/DECISION-LOG.md) sebagai `00-project.md` hingga `03-decision-log.md`.
2. Simpan premis asli apa adanya dalam brief. Pisahkan fakta dari penulis, interpretasi AI, usulan, dan `TBD`.
3. Identifikasi pertanyaan yang akan mengubah arah cerita, seperti pembaca sasaran, format, tema, batas konten, atau akhir yang diinginkan. Ajukan pertanyaan singkat dan terkelompok; jangan membebani penulis dengan detail yang belum diperlukan.
4. Catat batasan genre, gaya, konten, dan materi yang tidak boleh diubah. Jika penulis memberi kebebasan luas, tandai sebagai mandat eksplorasi, bukan persetujuan atas semua pilihan.
5. Periksa apakah premis mengandung isu usia/konten sensitif. Terapkan aturan di [`AGENTS.md`](AGENTS.md).

**Gerbang 0:** premis dan mandat kreatif cukup jelas untuk mengembangkan opsi; batas yang kritis sudah disepakati atau pekerjaan dibatasi ke area yang aman. `TBD` yang tidak menghalangi boleh diteruskan.

## Tahap 1 — Ideasi dan pilihan penulis

**Artefak:** `idea-batches/batch-NN.md`, `02-idea-bank.md`, dan `03-decision-log.md`. Gunakan [`templates/IDEA-BATCH.md`](templates/IDEA-BATCH.md) dan rubrik [`docs/idea-scoring.md`](docs/idea-scoring.md).

Jika penulis belum memberikan arah atau konsep spesifik yang dipilih, hasilkan batch pertama berisi **12 konsep cerita yang substantif dan berbeda**. Variasikan mesin konflik, pilihan tokoh, dunia/konteks, atau bentuk cerita—bukan sekadar mengganti nama dan latar. Setiap konsep memuat:

- ID unik, judul kerja, premis/logline, konflik dan taruhan, potensi alur/karakter, pembaca atau janji genre (bila diketahui);
- skor per dimensi, total berbobot, alasan, asumsi/ketidakpastian, dan status `🟡 DIPERTIMBANGKAN`;
- badge `⭐ REKOMENDASI` terpisah bila berguna; rekomendasi bukan pilihan penulis.

Jika sasaran pembaca/genre belum diketahui, jangan mengarangnya; nilai sementara terhadap premis dan nyatakan ketidakpastian. Jangan membuat klaim kebaruan pasar atau menjanjikan keberhasilan komersial tanpa riset.

Setelah satu batch, ringkas tema dan trade-off, lalu berhenti dan minta penulis memilih ID, meminta revisi/penggabungan, atau menolak batch dan meminta batch baru. Jangan otomatis membuat batch berikutnya. Batch lanjutan berada di file baru, umumnya 8 konsep yang menghindari arah yang ditolak. Jangan mengubah ide menjadi kanon atau melanjutkan story bible/outline sebelum penulis memilih secara eksplisit. Jika penulis telah memberi konsep yang jelas dan meminta langsung mengembangkannya, konfirmasikan apakah konsep itu pilihan final; jangan memaksa batch yang tidak diperlukan.

**Gerbang 1:** terdapat pilihan konsep yang eksplisit dari penulis, atau penulis secara eksplisit meminta proses tanpa pemilihan ide/batch. Catat pilihan dan alasan (jika tersedia) pada decision log; ide lain yang tidak dipilih tetap `🟡 DIPERTIMBANGKAN` kecuali ditolak secara eksplisit.

### Arah cerita dan kontrak pembaca

Setelah pilihan dibuat, tetapkan atau tandai sebagai `TBD`:

- pembaca sasaran dan ekspektasi genre/subgenre (boleh campuran);
- format dan kisaran panjang sebagai perkiraan;
- janji cerita: pengalaman, konflik, dan daya tarik utama bagi pembaca;
- tema, nada, sudut pandang, kala, serta batas konten;
- posisi pasar dan pembanding opsional. Pembanding hanya untuk menyatakan perbedaan/ekspektasi umum, bukan meniru suara atau menyalin elemen khas.

Penulis menyetujui arah atau menandainya sebagai hipotesis sebelum fondasi cerita dikunci.

## Tahap 2 — Story bible dan fondasi cerita

**Artefak:** salinan [`templates/STORY-BIBLE.md`](templates/STORY-BIBLE.md) sebagai `04-story-bible.md`.

Bangun hanya detail yang mendukung cerita: hook, konflik, tokoh, hubungan, dunia/latar, aturan, timeline, tema, suara naratif, serta hal yang sengaja dibiarkan misterius. Tandai unsur sebagai:

- **Kanon:** disetujui penulis atau telah dinyatakan sebagai fakta cerita.
- **Usulan:** pilihan yang menunggu persetujuan.
- **Belum diketahui:** belum diputuskan atau sengaja tidak dijelaskan.

Untuk elemen yang membutuhkan ketepatan (misalnya sejarah, medis, hukum, teknologi, budaya), pisahkan kebutuhan riset dari fakta kanon. Jangan mengisi kekosongan dengan detail faktual yang belum diverifikasi.

**Gerbang 2:** fondasi mendukung premis, motivasi tokoh dapat dipahami, aturan penting tidak saling bertentangan, dan keputusan besar telah dikonfirmasi.

## Tahap 3 — Arsitektur dan outline

**Artefak:** salinan [`templates/OUTLINE.md`](templates/OUTLINE.md) sebagai `05-outline.md`.

Pilih struktur yang sesuai cerita—tiga babak, episodik, nonlinear, ensemble, novella, atau bentuk lain. Struktur adalah alat, bukan aturan genre. Rancang:

- perubahan utama cerita dan pertanyaan dramatik;
- titik balik, eskalasi, klimaks, resolusi, dan akhir sesuai niat penulis;
- alur karakter dan hubungan;
- subplot dan hubungan sebab-akibat;
- urutan bab/adegan dengan tujuan, konflik, perubahan, dan kaitan ke alur utama.

Periksa bahwa setiap bagian penting memiliki sebab, konsekuensi, dan kontribusi. Pertahankan ruang untuk penemuan saat drafting, tetapi tandai area improvisasi agar kontinuitas tetap terjaga.

**Gerbang 3:** cerita memiliki arah dan akhir sementara yang memuaskan mandat; tidak ada konflik struktural utama yang belum disepakati. Penulis menyetujui outline atau secara eksplisit memilih drafting eksploratif.

## Tahap 4 — Drafting

**Artefak:** satu berkas per bab/segmen di `chapters/`, menggunakan [`templates/CHAPTER.md`](templates/CHAPTER.md) sebagai panduan.

1. Tulis sesuai rencana bab, POV, kala, suara, dan sasaran adegan.
2. Prioritaskan draf utuh dan konsisten daripada pemolesan kalimat berulang.
3. Setelah bab, cek motivasi, kontinuitas lokal, transisi, serta perubahan situasi/karakter.
4. Catat keputusan kanon baru pada story bible/continuity ledger, pertanyaan pada issue log, dan pilihan penulis pada decision log. Gunakan [`templates/CONTINUITY-LEDGER.md`](templates/CONTINUITY-LEDGER.md) dan [`templates/ISSUE-LOG.md`](templates/ISSUE-LOG.md).
5. Jika cerita menemukan arah lebih kuat, usulkan perubahan dan dampaknya; revisi bible/outline setelah disetujui.

**Gerbang 4:** semua bagian yang direncanakan memiliki draf atau status terbuka yang jelas; alur dapat dibaca dari awal hingga akhir; tidak ada placeholder yang disamarkan sebagai prosa final.

## Tahap 5 — Revisi mandiri dan revisi struktural

**Artefak:** draf revisi, laporan editorial, dan issue log. Simpan laporan di `editorial/reports/`.

Lakukan berurutan:

1. **Revisi struktural:** premis, plot, kausalitas, pacing, akhir, subplot, dan konsistensi nada.
2. **Revisi karakter:** tujuan, pilihan, perubahan, hubungan, dan suara yang berbeda.
3. **Revisi adegan/bab:** fungsi adegan, konflik, perubahan keadaan, eksposisi, dan transisi.
4. **Revisi prosa:** kejelasan, ritme, repetisi, dialog, diksi, serta konsistensi POV/kala.

Gunakan [`templates/EDITORIAL-REPORT.md`](templates/EDITORIAL-REPORT.md). Prioritaskan isu berdasarkan dampak (kritis/tinggi/sedang/rendah) dan tunjukkan bukti spesifik. Pisahkan temuan objektif dari selera. Jangan menerapkan perubahan besar otomatis tanpa persetujuan.

**Gerbang 5:** isu kritis dan tinggi ditangani atau secara sadar diterima penulis; revisi tidak merusak kanon, suara, atau tujuan cerita.

## Tahap 6 — Kontinuitas, riset, dan sensitivitas

**Artefak:** `editorial/continuity-ledger.md`, catatan sumber, dan laporan pemeriksaan yang relevan.

- Cocokkan timeline, usia, lokasi, benda, luka, pengetahuan tokoh, hubungan, aturan dunia, dan detail berulang.
- Verifikasi klaim faktual yang berdampak pada kredibilitas. Catat sumber, tanggal akses, klaim yang didukung, dan keterbatasannya.
- Periksa representasi dan materi sensitif sesuai sasaran pembaca dan niat penulis. Ini adalah pemeriksaan untuk menemukan risiko dan pilihan revisi, bukan sertifikasi atau pengganti pembaca ahli.
- Pastikan klasifikasi usia dan peringatan konten sejalan dengan naskah aktual, target, wilayah, dan kanal distribusi.

**Gerbang 6:** kontradiksi yang mengganggu sudah diperbaiki atau didokumentasikan; klaim penting terverifikasi/ditandai; risiko konten dan klasifikasi ditinjau.

## Tahap 7 — Beta reader dan iterasi

**Masukan opsional:** pembaca beta/editor manusia. AI tidak boleh mengarang respons pembaca.

Kelompokkan umpan balik berdasarkan pola, bukan sekadar jumlah suara. Bedakan:

- kebingungan yang konsisten;
- respons emosional dan bagian yang berkesan;
- ekspektasi genre/pembaca;
- preferensi individu;
- usulan solusi (boleh ditolak).

Catat keputusan menerima/menolak dan alasannya. Revisi kembali ke tahap yang relevan, lalu periksa efek sampingnya.

**Gerbang 7:** umpan balik yang paling berdampak telah diputuskan dan keputusan revisi konsisten dengan niat penulis.

## Tahap 8 — Copyedit, proof, dan kesiapan produksi

**Artefak:** naskah terkunci untuk pemeriksaan akhir, laporan proof, dan salinan [`templates/PUBLISHING-PACKAGE.md`](templates/PUBLISHING-PACKAGE.md) di `publishing/package.md`.

- Copyedit: tata bahasa, ejaan, tanda baca, konsistensi istilah, dan style sheet.
- Proofread: kesalahan tersisa setelah tata letak/format final. Bila belum ada layout, nyatakan pemeriksaan sebagai proof naskah, bukan proof cetak.
- Pastikan judul, nama, urutan bagian, hak/izin materi pihak ketiga, metadata, blurb, dan peringatan konten diperiksa penulis.
- Validasi format keluaran terhadap persyaratan penerbit/platform yang dipilih. Jangan mengklaim validasi platform jika persyaratan terkini belum diperiksa.

**Gerbang 8:** tidak ada isu kritis terbuka; berkas final dan metadata cocok; klasifikasi/izin/format telah ditinjau; penulis menyetujui versi rilis.

## Tahap 9 — Publikasi dan pascapublikasi

AI dapat menyiapkan deskripsi, metadata, materi promosi, dan checklist. Hanya penulis/penerbit yang memutuskan kanal, tanggal, harga, kontrak, unggah, distribusi, serta publikasi. Konfirmasi eksplisit diperlukan sebelum tindakan yang mengirimkan konten ke pihak luar.

Setelah rilis, simpan nomor versi, tanggal, kanal, dan errata. Perubahan setelah rilis dicatat sebagai revisi edisi; jangan menimpa berkas final tanpa jejak versi.

## Definisi selesai

Proyek selesai ketika kriteria gerbang yang disepakati telah dipenuhi, keputusan tersisa dicatat, penulis menyetujui paket rilis, dan salinan final dapat diidentifikasi. “Selesai” tidak berarti jaminan penjualan, penerimaan penerbit, kepatuhan semua yurisdiksi, atau ketiadaan kesalahan.
