# wf-story

Workflow dan template untuk mengembangkan novel dengan bantuan AI, dari premis awal hingga naskah dan paket publikasi yang siap ditinjau.

Workflow ini tidak mengunci genre, panjang, gaya, atau bentuk cerita. Keputusan kreatif tetap milik penulis; AI membantu mengembangkan, menulis, memeriksa, dan menyiapkan materi secara bertahap.

## Mulai cepat

1. Baca [`AGENTS.md`](AGENTS.md) dan [`WORKFLOW.md`](WORKFLOW.md) sebelum memulai proyek.
2. Untuk memulai cerita, gunakan prompt siap salin di [`prompts/mulai-novel.md`](prompts/mulai-novel.md). Prompt ini pasif dan hanya dijalankan atas permintaan eksplisit.
3. Simpan setiap novel di folder proyek mandiri `stories/YYYYMMDD-HHmmss-slug/`. Salin template yang relevan dari [`templates/`](templates/); jangan menulis materi cerita ke folder template.
4. Isi brief dengan premis dan batas kreatif. Tandai hal yang belum diputuskan sebagai `TBD`. Jika arah cerita terbuka, AI menyusun batch konsep dan berhenti agar penulis memilih sebelum bible atau outline dibuat.
5. Jalankan tahap workflow berurutan. Simpan naskah per bab, catat keputusan kanon dan masalah terbuka, lalu siapkan paket publikasi. Jangan mengirim atau menerbitkan karya ke layanan eksternal tanpa persetujuan eksplisit penulis.

## Isi repo

- [`AGENTS.md`](AGENTS.md): aturan kerja untuk agen AI dan kolaborator.
- [`WORKFLOW.md`](WORKFLOW.md): tahapan, artefak, dan gerbang mutu dari awal sampai publikasi.
- [`QUALITY-STANDARD.md`](QUALITY-STANDARD.md): standar mutu naskah, editorial, representasi, dan kesiapan rilis.
- [`docs/idea-scoring.md`](docs/idea-scoring.md): rubrik transparan untuk membandingkan opsi konsep, bukan menggantikan pilihan penulis.
- [`prompts/`](prompts/): prompt starter pasif siap salin untuk memulai proyek.
- [`templates/`](templates/): formulir dan dokumen starter yang dapat disalin ke proyek cerita.
- [`qa/`](qa/): catatan pemeriksaan mutu workflow; setiap QA dicatat di laporan bertanggal.

## Prinsip kerja

- Genre dan bentuk cerita ditentukan oleh premis, pembaca sasaran, dan pilihan penulis; tidak ada genre yang diasumsikan.
- Pisahkan fakta kanon dari opsi brainstorming. Perubahan kanon harus tercatat.
- Jangan mengarang hasil riset, kutipan, dukungan pasar, ataupun umpan balik pembaca.
- Klasifikasi usia mengikuti konten aktual, target pembaca, yurisdiksi, dan aturan kanal distribusi. Label `21+` bukan pengganti pemeriksaan tersebut.
- AI menyiapkan rekomendasi dan materi; keputusan kreatif, persetujuan final, dan tindakan publikasi tetap pada penulis.

Lihat [`WORKFLOW.md`](WORKFLOW.md) untuk prosedur lengkap dan [`templates/PROJECT-BRIEF.md`](templates/PROJECT-BRIEF.md) untuk memulai.
