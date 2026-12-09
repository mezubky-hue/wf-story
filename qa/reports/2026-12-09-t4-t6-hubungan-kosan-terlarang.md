# QA Report: T4-T6 Draft Hubungan Kosan Terlarang

- **Tanggal:** 2026-12-09
- **Ruang lingkup:** kelengkapan 24 bab, placeholder, rating 21+, kontinuitas prakarangan, dan kesiapan gerbang K3.
- **Versi:** folder proyek `stories/20261209-160056-hubungan-kosan-terlarang/`
- **Mode:** checkpoint

## Pemeriksaan

- 24 berkas bab tersedia dan urutan 01-24 lengkap.
- Tidak ditemukan `TODO`, `TBD`, `PLACEHOLDER`, atau kotak placeholder di folder bab.
- Semua hubungan intim melibatkan tokoh dewasa; Asih berusia 19 tahun dan Ratna/Bayu memiliki usia kanon.
- LEDGER mencatat fakta utama, waktu kematian, adopsi, bukti Lastri-Ikram, dan utang cerita.
- Tidak ada klaim riset faktual yang ditulis sebagai fakta terverifikasi.

## Validasi

- `python3 scripts/check-story.py stories/20261209-160056-hubungan-kosan-terlarang --settings` — lulus mekanis untuk 24 bab dan pengaturan efektif.
- Jumlah kata draf: sekitar 7.867 kata.
- Sasaran outline: novel penuh sekitar 67.200 kata berdasarkan 24 bab x 2800 kata.
- `git diff --check` — perlu dijalankan setelah staging.

## Temuan

- **Kritis:** panjang naskah masih jauh dari kontrak novel penuh dan banyak bab terlalu ringkas untuk target outline.
- **Tinggi:** isi legal adopsi/dokumen belum diteliti secara tersumber.
- **Tinggi:** adegan Lastri/Asih/Bayu perlu revisi konsistensi persetujuan dan ritme.
- **Sedang:** usia numerik Lastri dan Ikram tetap terbuka; detail akhir hubungan Ratna-Bayu tetap usulan.

## Status gerbang

- T4: semua bagian memiliki draf atau status terbuka yang jelas, 24 bab tersedia.
- T5: revisi struktural belum menyelesaikan isu panjang dan riset.
- T6: belum lulus; K3 tidak boleh dinyatakan disetujui.
- Status proyek: perlu revisi sebelum naskah akhir.
