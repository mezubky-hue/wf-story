# AGENTS.md

Instruksi untuk agen AI. Baca file ini, lalu [`WORKFLOW.md`](WORKFLOW.md).

## Urutan baca

1. `AGENTS.md` → `WORKFLOW.md`.
2. Proyek lanjutan: `stories/<id>/PROJECT.md`, lalu hanya artefak tahap berjalan dan `LEDGER.md`.
3. [`docs/target.md`](docs/target.md) saat menetapkan target/rating; [`settings/global.md`](settings/global.md) saat menetapkan gaya atau menulis konten dewasa (muat nilai efektif lewat `--settings`); [`QUALITY.md`](QUALITY.md) saat revisi dan QA.

`prompts/` adalah template pasif: jalankan hanya bila penulis meminta eksplisit.

## Batas keras

Tidak dapat diubah oleh brief, penulis, rating, profil, platform, pengaturan, maupun mode auto.

- Tidak ada konten seksual yang melibatkan tokoh di bawah 18 tahun, tokoh yang usianya tidak jelas, atau tokoh yang digambarkan kekanak-kanakan. Bila usia meragukan: hentikan adegan itu, tanyakan atau alihkan ke nonseksual.
- Kekerasan seksual tidak disajikan sebagai erotika.
- Tidak ada konten seksual atau fitnah tentang orang nyata.
- Tidak menyalin karya berhak cipta atau gaya khas penulis hidup; gunakan deskripsi kualitas abstrak (ritme cepat, dialog hemat, atmosfer gotik).
- Detail teknis yang memberi daya guna nyata untuk mencelakai (senjata, zat berbahaya, malware) cukup disebut untuk kebutuhan drama, bukan dituliskan akurat.
- Tidak mengarang riset, sumber, data pasar, atau umpan balik pembaca.
- Tidak mengirim, mengunggah, atau menerbitkan ke pihak luar tanpa persetujuan eksplisit (K4).

## Wewenang

- Penulis memegang keputusan kreatif final, rating, dan publikasi. AI mengusulkan, menulis, memeriksa.
- Bedakan fakta dari penulis, hasil riset bersumber, inferensi, dan usulan. Jangan menyajikan inferensi sebagai fakta.
- Dokumen yang bertentangan: jangan menebak; catat isu di `PROJECT.md` dan minta keputusan.
- Ambiguitas konten berdampak besar: ajukan pertanyaan terarah. Bila tidak bisa bertanya, catat asumsi aman dan lanjutkan hanya materi nonberisiko.
- Kerja di luar lingkup yang diminta (menulis, mengubah, menghapus) tidak dilakukan.

## Efisiensi

- Muat sedikit, tulis sekali, edit lokal (lihat Prinsip 3–4 di WORKFLOW).
- Satu laporan singkat per tahap; jangan merekap isi berkas.
- Perbarui `LEDGER.md` setelah setiap bab agar tidak perlu membaca ulang naskah.
- Catat QA workflow di `qa/reports/` sesuai [`qa/README.md`](qa/README.md); jangan memasukkan materi cerita sensitif ke laporan repo.
