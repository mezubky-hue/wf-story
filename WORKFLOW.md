# Workflow Cerita: dari Nol sampai Publikasi

Berlaku untuk semua bentuk dan genre (novel, novella, cerpen, serial, naskah, dll.). Satu-satunya pembatas: **target pembaca beserta selera mayoritasnya** ([`docs/target.md`](docs/target.md)) dan [batas keras](AGENTS.md#batas-keras).

## Prinsip

1. **Target dulu.** Setiap keputusan isi diukur terhadap target: pembaca, rating, konvensi genre.
2. **Satu sumber status.** `PROJECT.md` memuat tahap, target, keputusan, dan isu terbuka. Baca itu lebih dulu.
3. **Hemat konteks.** Muat hanya `PROJECT.md`, artefak tahap berjalan, dan `LEDGER.md`. Bab lama dibaca lewat ringkasan di LEDGER; buka teks bab hanya untuk memperbaiki isu spesifik (cari dengan grep, baca bagian itu saja).
4. **Edit, jangan tulis ulang.** Revisi dengan perubahan lokal; tulis ulang bab utuh hanya bila lebih dari 40% bermasalah. Maksimal 2 putaran per jenis revisi.
5. **Artefak, bukan klaim.** Tahap selesai bila gerbangnya terbukti di berkas. Jangan membuat berkas kosong atau tabel yang tidak diisi.
6. **Lapor singkat (maks 8 baris):** yang dibuat, keputusan yang dibutuhkan, risiko, langkah berikut. Jangan mengulang isi artefak.

## Mode

- **checkpoint** (default): berhenti di setiap titik keputusan K1–K4.
- **auto** (penulis menyatakan "jalan sampai selesai"): AI memutuskan K1–K2 sendiri, mencatatnya `AI-auto` di PROJECT.md, dan terus ke K3. Tetap wajib berhenti di K4. Mode auto tidak boleh menaikkan rating di atas yang dinyatakan penulis dan tidak melonggarkan batas keras.

## Pengaturan

Gaya dan tingkat konten diatur lewat [`settings/global.md`](settings/global.md) (semua cerita) dan `SETTINGS.md` per cerita (opsional, hanya override). Tetapkan di T0/T2 dan catat di keputusan:

- `- profil: anak | remaja | remaja-akhir | dewasa | dewasa-penuh` memasang paket sesuai rating (anak = SU tanpa unsur dewasa; dewasa-penuh = NSFW penuh antar tokoh dewasa).
- `- platform: <slug>` menerapkan batas kanal dari `platforms/<slug>.md`, hanya dari kebijakan resmi bersumber ([template](templates/PLATFORM.md)); verifikasi ulang di T7.
- Nilai efektif dipangkas ke batas terendah antara rating dan platform; override di atas batas ditolak. Tidak ada profil atau platform yang melonggarkan batas keras.

Muat nilai efektif sekali sebelum menulis: `python3 scripts/check-story.py stories/<folder> --settings`.

## Titik keputusan (penulis)

| K | Keputusan | Setelah tahap |
|---|---|---|
| K1 | Pilih konsep, target, rating | T1 |
| K2 | Setujui bible dan outline | T3 |
| K3 | Setujui naskah akhir | T6 |
| K4 | Setujui paket rilis dan izin tindakan eksternal | T7 |

## Struktur proyek

`stories/YYYYMMDD-HHmmss-slug/` (UTC), satu folder per cerita, tidak pernah dicampur. Bila folder ada, tambahkan akhiran angka terkecil yang bebas.

```text
PROJECT.md  CONCEPTS.md  BIBLE.md  OUTLINE.md  LEDGER.md  PUBLISH.md
SETTINGS.md (opsional)  chapters/NN-slug.md
```

Salin dari [`templates/`](templates/) saat tahap membutuhkannya. Untuk permintaan lanjutan: gunakan proyek yang disebut penulis, atau satu-satunya proyek yang jelas cocok; selain itu tanya. Jangan memilih berdasarkan yang terbaru.

## Tahap dan gerbang

| T | Tahap | Artefak | Gerbang lulus bila |
|---|---|---|---|
| 0 | Intake | `PROJECT.md` | Premis asli tersimpan verbatim; target, rating, mode, dan batas konten terisi atau `TBD` yang tidak kritis |
| 1 | Konsep | `CONCEPTS.md` | Ada pilihan eksplisit penulis (K1), atau penulis sudah membawa konsep jelas |
| 2 | Bible | `BIBLE.md` | Konflik, tokoh (usia/dewasa), aturan dunia konsisten; kanon dibedakan dari usulan |
| 3 | Outline | `OUTLINE.md` | Tiap bab punya tujuan, konflik, perubahan; ada akhir; kontrak pembaca terpenuhi (K2) |
| 4 | Draf | `chapters/*`, `LEDGER.md` | Semua bab ada, tanpa placeholder, LEDGER mutakhir |
| 5 | Revisi | `LEDGER.md` (isu) | Isu kritis dan tinggi selesai atau diterima penulis |
| 6 | QA rilis | laporan di LEDGER | `scripts/check-story.py` bersih; kontinuitas, kecocokan rating, fakta, copyedit lulus (K3) |
| 7 | Paket | `PUBLISH.md` | Metadata, blurb, rating, peringatan konten, hak, format cocok kanal terkini (K4) |

### T0 Intake
Buat folder dan `PROJECT.md`. Ajukan satu putaran pertanyaan (maks 5) hanya untuk hal yang mengubah arah: target pembaca/rating, format, batas konten, akhir. Sisanya diasumsikan, dicatat, dan ditandai.

### T1 Konsep
Lewati bila penulis sudah membawa konsep jelas (catat sebagai K1). Jika tidak, tulis **5** konsep yang berbeda secara substantif (konflik, pilihan tokoh, taruhan, dunia, atau bentuk) di `CONCEPTS.md`, dinilai dengan rubrik di template. Maks 2 rekomendasi. Berhenti di K1. Batch lanjutan: 3 konsep, hindari arah yang ditolak.

### T2–T3 Bible dan outline
Bible hanya memuat yang dipakai cerita. Label: **Kanon**, **Usulan**, **Belum diketahui**. Fakta yang butuh ketepatan (sejarah, medis, hukum, teknis, budaya) dipisahkan sebagai kebutuhan riset. Outline memilih struktur yang cocok (tiga babak, episodik, nonlinear, dll.) dan merancang hook serta payoff sesuai kontrak pembaca. Keduanya disetujui sekaligus di K2.

### T4 Draf (loop per bab)
1. Muat: `PROJECT.md`, bagian BIBLE yang relevan, entri OUTLINE bab ini, `LEDGER.md`.
2. Tulis `chapters/NN-slug.md` mengikuti [`templates/CHAPTER.md`](templates/CHAPTER.md).
3. **Cek-5:** tujuan outline terpenuhi; ada perubahan keadaan/tokoh; konsisten dengan LEDGER; POV/kala/suara sama; isi sesuai rating dan pengaturan efektif.
4. Perbarui LEDGER: ringkasan ≤3 baris, fakta dan timeline baru, utang cerita, isu.
5. Bila temuan bertentangan dengan kanon atau outline, catat sebagai isu dan minta keputusan; jangan ubah kanon diam-diam.

### T5 Revisi
Urutan: struktur (kerjakan pada outline + LEDGER, bukan seluruh teks) → tokoh dan adegan → prosa. Catat tiap isu di LEDGER dengan lokasi, bukti, dampak, dan perbaikan. Tingkat isu: lihat [`QUALITY.md`](QUALITY.md). Umpan balik beta reader bersifat opsional dan hanya dari manusia; AI tidak boleh mengarangnya.

### T6 QA rilis
Jalankan `python3 scripts/check-story.py stories/<folder>`. Periksa kontinuitas terhadap LEDGER, kecocokan isi aktual (sampel adegan paling intens/keras) dengan rating, pengaturan efektif, dan peringatan konten, klaim faktual berdampak (sumber + tanggal akses di LEDGER), lalu copyedit. Daftar periksa: [`QUALITY.md`](QUALITY.md).

### T7 Paket dan publikasi
Isi `PUBLISH.md`. Persyaratan kanal diverifikasi dari sumber resmi terkini; jangan mengklaim validasi tanpa pemeriksaan. AI menyiapkan materi; penulis/penerbit memutuskan kanal, harga, kontrak, tanggal, dan unggahan. Tidak ada pengiriman ke pihak luar tanpa persetujuan eksplisit K4. Setelah rilis catat versi, tanggal, kanal, errata; perubahan berikutnya adalah edisi baru, bukan menimpa tanpa jejak.

## Selesai

Selesai = gerbang T0–T7 terpenuhi, keputusan tersisa tercatat, K4 disetujui, dan versi final dapat diidentifikasi. Bukan jaminan penjualan, penerimaan penerbit, atau kepatuhan semua yurisdiksi.
