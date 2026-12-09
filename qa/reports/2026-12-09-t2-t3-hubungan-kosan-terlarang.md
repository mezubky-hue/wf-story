# QA Report: T2-T3 Hubungan Kosan Terlarang

- **Tanggal:** 2026-12-09
- **Ruang lingkup:** migrasi metadata ke struktur workflow terbaru, Bible, outline, pengaturan efektif 21+, dan kesiapan gerbang K2.
- **Versi:** folder proyek `stories/20261209-160056-hubungan-kosan-terlarang/`
- **Mode:** checkpoint

## Pemeriksaan

- Konsep aktif I04 tetap konsisten sebagai ensemble empat POV.
- Rating penulis 21+ dipertahankan di PROJECT dan SETTINGS.
- Semua tokoh adegan dewasa memiliki status usia jelas; usia Lastri/Ikram numerik ditandai terbuka.
- Persetujuan antar tokoh dimasukkan sebagai aturan kanon; kekerasan seksual tidak dijadikan erotika.
- Bible membedakan Kanon, Usulan, dan kebutuhan riset.
- Outline mencakup 24 bab dengan tujuan, konflik, perubahan, hook, perkiraan panjang, dan konten sensitif.
- LEDGER awal memuat keadaan pra-draf dan isu terbuka.
- Tidak ada draf naskah atau klaim riset faktual yang dibuat.

## Validasi

- `python3 scripts/check-story.py stories/20261209-160056-hubungan-kosan-terlarang --settings` — lulus.
- Nilai efektif memuat rating 21+, POV bergantian, kala lampau, adegan seksual eksplisit untuk pelaku dewasa, dan batas keras tetap dijaga.
- `git diff --check` — lulus.

## Status gerbang

- K2 belum lulus karena Bible dan outline menunggu persetujuan penulis.
- Kriteria T2: konsistensi konflik, tokoh, usia, dan aturan dunia — lulus sebagai usulan.
- Kriteria T3: setiap bab memiliki tujuan, konflik, perubahan, dan akhir sementara — lulus sebagai usulan.
- Status proyek: menunggu keputusan penulis pada K2.

## Keputusan terbuka

- Usia numerik Lastri dan Ikram.
- Bentuk hubungan akhir Ratna-Bayu.
- Kanal/penerbit dan batas platform resmi.
- Detail adopsi dan dokumen perlu riset pada tahap lanjut.
