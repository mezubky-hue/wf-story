# QA: pengaturan global dan per cerita (gaya, bunyi, batin, konten dewasa)

- **Tanggal:** 2026-12-06
- **Diperiksa:** perubahan dari `559c958`: `settings/global.md`, `templates/SETTINGS.md`, `scripts/settings.py`, perubahan `check-story.py`, `check-repo.py`, WORKFLOW, AGENTS, README, QUALITY, `docs/target.md`.
- **Kriteria:** mendukung banyak cerita dengan pengaturan terpisah; pengaturan global dan override per cerita; berdasar praktik profesional bersumber; ditegakkan mekanis; tidak melonggarkan batas keras; tetap ringkas.

## Jawaban desain

- **Banyak cerita:** didukung sejak v2 (satu folder per cerita, `PROJECT.md` per cerita). Kini tiap cerita dapat punya `SETTINGS.md` sendiri; pengaturan satu cerita tidak memengaruhi cerita lain (diuji, lihat bawah).
- **Global dan per cerita:** `settings/global.md` memuat 25 kunci dalam 5 kelompok (narasi, batin dan suara hati, bunyi, indra, konten dewasa). Urutan: batas keras › batas rating › `SETTINGS.md` › global. Hanya override yang ditulis di cerita.
- **Contoh yang diminta:** bunyi langkah/aksi (`bunyi-aksi`: tersirat/deskriptif/onomatope), tawa (`tawa`), suara hati (`suara-hati`, `kedalaman-batin`, `frekuensi-batin`, `gaya-batin`), kuota kata tiruan bunyi (`onomatope`), anatomi dan adegan dewasa 21+ (`adegan-seks`, `deskripsi-tubuh`, `istilah-anatomi`, `vokalisasi`, `fokus-intim`).
- **Konten dewasa:** nilai efektif dipangkas ke maks rating. Default 21+ sengaja belum `eksplisit`; penulis harus meng-override sadar. Batas keras (tokoh dewasa, persetujuan) tidak dapat diubah pengaturan.

## Dasar fakta

Diriset 2026-12-06 dan dirangkum di `settings/global.md#dasar`: CMOS (kutip pikiran opsional, pikiran tak langsung tanpa penanda), skala "cabai" 1–5 Penguin Random House (populer tetapi tidak disepakati semua pembaca, jadi tidak dijadikan standar), Jericho Writers (bunyi secukupnya, kata cocok dengan bunyi), Van Tol (kata penyaring, sensasi tubuh, pikiran terpecah). Ini konvensi praktik, bukan standar baku; dicatat demikian.

## Validasi

| Pemeriksaan | Hasil |
|---|---|
| `check-repo.py`: skema valid (default sah, Maks 4 nilai dan tidak menurun), ≥20 kunci, rujukan di WORKFLOW, anggaran, tautan | OK (19 dokumen, 25.574 B) |
| Cerita 21+ dengan override `adegan-seks: eksplisit`, `tawa`, `bunyi-aksi`, `panjang-bab-kata` | Lulus; nilai efektif benar |
| Cerita 17+ dengan `adegan-seks: eksplisit` | Ditolak: melebihi batas (maks tersirat) |
| Cerita 13+ dan SU tanpa SETTINGS | Default dipangkas benar (mis. 13+: adegan-seks tidak-ada, bahasa-kasar ringan; SU: kekerasan ringan, bahasa-kasar bersih) |
| Override rusak (kunci palsu, nilai salah, baris malformat, kunci ganda, angka di luar rentang) | 5 temuan tepat |
| Regresi fixture lama (lulus dan gagal) | Perilaku tidak berubah |

## Temuan dan tindakan

| ID | Tingkat | Temuan | Tindakan |
|---|---|---|---|
| QA-01 | Sedang | Tanpa skema, nilai gaya dan konten dewasa hanya prosa sehingga tidak dapat ditegakkan | Skema bertipe dengan batas per rating dan validator |
| QA-02 | Rendah | Anggaran total 26 KB akan terlampaui | Dinaikkan ke 30 KB; `settings/global.md` dibatasi 6.800 B (aktual 5.602 B) |
| QA-03 | Rendah | `__pycache__` dapat ikut ter-commit | `.gitignore` ditambahkan |

## Keterbatasan dan isu terbuka

- Validator memeriksa pengaturan, bukan isi naskah. Kecocokan teks aktual dengan pengaturan tetap pemeriksaan T6 (sampel adegan paling intens), oleh peninjau independen atau penulis.
- Pemetaan rating ke batas adalah label internal; klasifikasi resmi per wilayah dan kanal harus diverifikasi saat rilis.
- Belum diuji pada proyek cerita nyata end-to-end.
- Pengaturan baru perlu ditambahkan lewat skema (satu baris); belum ada pengaturan untuk genre tertentu atau seri berbab banyak.
