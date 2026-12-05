# QA Report: Novel Workflow

- **Tanggal:** 2026-12-05
- **Ruang lingkup:** repository workflow penulisan novel, instruksi agen, template, ideasi, dan gerbang keputusan.
- **Konteks versi:** pemeriksaan terhadap workflow awal di working tree; tidak ada commit SHA yang ditetapkan.
- **Metode:** telaah dokumen, pemeriksaan tautan internal, dan validasi konsistensi artefak/rubrik/prompt.

## Temuan

### QA-01 — Tidak ada prompt starter yang dapat memulai tahap ideasi

- **Prioritas:** Tinggi
- **Bukti:** repository hanya menyediakan panduan umum di `WORKFLOW.md`; tidak ada direktori prompt atau prompt siap salin.
- **Dampak:** penulis/agen tidak memiliki instruksi sekali-pakai yang konsisten untuk intake premis, membuat proyek, menghasilkan opsi, dan berhenti menunggu keputusan.
- **Tindakan:** diperbaiki. Ditambahkan `prompts/mulai-novel.md` sebagai template pasif dengan prompt siap salin dan instruksi untuk membuat batch ide lalu meminta pilihan penulis.

### QA-02 — Gerbang pemilihan ide belum tegas dan tidak punya rekam pilihan yang terstruktur

- **Prioritas:** Tinggi
- **Bukti:** Tahap 1 sebelumnya hanya menyarankan 2–4 konsep dan gerbangnya mengizinkan arah berjalan sebagai hipotesis, tanpa status opsi atau format keputusan.
- **Dampak:** AI dapat melanjutkan ke bible/outline sebelum penulis memilih; rekomendasi berpotensi disalahartikan sebagai keputusan.
- **Tindakan:** diperbaiki. Workflow kini memakai batch ber-ID, status eksplisit, pilihan penulis sebelum fondasi cerita dikunci, siklus batch lanjutan, rubrik berbobot, dan template bank ide/log keputusan.

### QA-03 — Dukungan multi-cerita belum menentukan batas proyek dan cara memilih proyek lanjutan

- **Prioritas:** Tinggi
- **Bukti:** README menyebut folder terpisah tetapi tidak menentukan konvensi lokasi/nama, struktur, atau cara memilih dari beberapa proyek.
- **Dampak:** artefak cerita dapat tercampur atau agen dapat melanjutkan proyek yang salah.
- **Tindakan:** diperbaiki. Workflow/AGENTS menetapkan `stories/YYYYMMDD-HHmmss-slug/`, struktur per proyek, timestamp UTC, aturan collision, dan kewajiban meminta pilihan bila proyek lanjutan ambigu. Tiap folder tetap dapat memakai genre dan brief berbeda.

### QA-04 — Tidak ada mekanisme permanen untuk mencatat hasil QA repository

- **Prioritas:** Sedang
- **Bukti:** belum ada konvensi atau direktori laporan QA.
- **Dampak:** temuan, perbaikan, dan hasil pemeriksaan tidak memiliki jejak yang dapat ditinjau atau dibandingkan.
- **Tindakan:** diperbaiki. Ditambahkan `qa/README.md` yang mewajibkan laporan baru per pemeriksaan dan laporan ini sebagai rekam audit.

### QA-05 — Template awal tidak mencakup metadata proyek, batch ide, dan keputusan author

- **Prioritas:** Sedang
- **Bukti:** template tersedia untuk brief dan tahap lanjut, tetapi tidak ada indeks batch, template skor ide, metadata proyek, atau decision log.
- **Dampak:** tahapan ideasi tidak memiliki artefak konsisten untuk melanjutkan kerja lintas sesi.
- **Tindakan:** diperbaiki dengan template metadata, idea bank, idea batch, dan decision log, serta tautan tahap di README/WORKFLOW.

## Validasi dan hasil

- `git diff --check` — **Lulus**.
- Pemeriksaan semua tautan Markdown relatif — **Lulus**.
- Pemeriksaan keberadaan artefak yang dirujuk workflow — **Lulus**.
- Jumlah bobot rubrik ide — **100**, lulus.
- Prompt starter pasif, batch berisi 12 konsep, dan berhenti di gerbang pilihan — **Lulus**.
- Aturan iterasi batch dan pemilihan proyek multi-cerita — **Lulus**.

Validator sementara pertama kali gagal karena parser tabel dan pencocokan frasa pada skrip pemeriksaan yang terlalu spesifik; validator diperbaiki dan seluruh pemeriksaan di atas lulus. Tidak ditemukan kegagalan repository dari hal tersebut.

## Status akhir

- **Temuan prioritas tinggi/menengah terbuka:** tidak ada yang diketahui dalam cakupan pemeriksaan ini.
- **Batas QA:** ini adalah pemeriksaan dokumentasi dan konsistensi workflow, bukan validasi editorial atas naskah novel atau pemeriksaan hukum/penerbit.
- **Langkah penggunaan berikutnya:** gunakan `prompts/mulai-novel.md` bersama premis; setelah batch ide, pilih ID atau minta batch revisi sebelum fondasi/outline dikembangkan.
