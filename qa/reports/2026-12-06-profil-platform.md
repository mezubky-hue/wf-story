# QA: profil rating dan batas platform

- **Tanggal:** 2026-12-06
- **Diperiksa:** perubahan dari `44c8e13`: tabel Profil dan kunci `tingkat-baca` di `settings/global.md`, `templates/PLATFORM.md`, `scripts/settings.py` (ditulis ulang), `check-story.py`, `check-repo.py`, WORKFLOW, AGENTS, README, `docs/target.md`.
- **Kriteria:** workflow mencakup cerita anak (tanpa unsur dewasa), remaja dengan batas, dewasa 21+, NSFW penuh antar tokoh dewasa, dan cerita untuk platform tertentu; batas keras tidak dapat dilonggarkan; aturan platform tidak boleh dikarang.

## Perubahan

- **Profil:** `anak` (SU), `remaja` (13+), `remaja-akhir` (17+), `dewasa` (21+), `dewasa-penuh` (21+). Satu baris `- profil: <nama>` di `SETTINGS.md`; rating cerita harus sama dengan rating profil.
- **Platform:** `- platform: <slug>` menerapkan `platforms/<slug>.md`. Berkas wajib memuat Sumber berisi URL dan tanggal akses, hanya boleh membatasi kunci konten dewasa, dan tidak dapat melonggarkan batas rating (batas = yang terendah).
- **Cerita anak:** kunci baru `tingkat-baca` (dini/anak/remaja/umum); profil anak memakai kalimat pendek, kata tiruan bunyi lebih sering (praktik umum untuk pembaca anak), kekerasan tersirat, bahasa bersih. Batas rating SU tetap menolak unsur seksual.
- **NSFW penuh:** `dewasa-penuh` menaikkan semua kunci dewasa ke maksimum 21+. "Tanpa batasan" didefinisikan sebagai tanpa batas selain batas keras; batas keras tidak dapat dimatikan profil, platform, atau pengaturan.
- Tidak ada aturan platform yang disertakan: tanpa platform yang disebut dan kebijakan resmi yang diverifikasi, mengisinya akan berupa karangan.

## Validasi

| Skenario (fixture) | Hasil |
|---|---|
| `anak` pada cerita SU | Lulus; unsur dewasa dipangkas ke minimum |
| `anak` pada cerita 21+ | Ditolak: rating profil tidak cocok |
| `anak` + `adegan-seks: sensual` pada SU | Ditolak: melebihi batas rating |
| `dewasa-penuh` pada 21+ | Lulus; semua kunci dewasa maksimum |
| `remaja-akhir` pada 17+ | Lulus; seks tersirat, kekerasan intens |
| 21+ `dewasa-penuh` + platform ketat | Lulus; adegan-seks dan bahasa-kasar dipangkas ke batas platform |
| Override eksplisit di atas batas platform | Ditolak |
| Platform tanpa Sumber / tidak ada / profil tidak dikenal | Ditolak, pesan tepat |
| Platform yang lebih longgar dari rating (17+) | Batas rating menang |
| `check-repo.py`: skema, profil (override sah dan di bawah batas rating tiap profil), profil wajib ada, template, rujukan | OK (21 dokumen, 28.964 B) |
| Regresi fixture cerita lama dan pengaturan sebelumnya | Perilaku tidak berubah |

## Temuan dan tindakan

| ID | Tingkat | Temuan | Tindakan |
|---|---|---|---|
| QA-01 | Sedang | Tidak ada paket siap pakai untuk skenario anak, remaja, NSFW penuh; pengguna harus menyusun override manual | Tabel Profil tervalidasi (override tiap profil diperiksa terhadap batas ratingnya) |
| QA-02 | Tinggi | Batas platform tidak ada; risiko diisi dari ingatan | Wajib bersumber URL + tanggal; tidak ada platform bawaan |
| QA-03 | Rendah | Anggaran dokumen mepet (total 28,9 KB dari 30 KB) | Anggaran per berkas disesuaikan; total tetap 30 KB sebagai pagar |

## Keterbatasan

- Profil dan batas rating adalah label internal, bukan klasifikasi resmi. Platform nyata perlu berkas `platforms/<slug>.md` yang diisi dan diverifikasi manusia atau agen dari kebijakan resmi terkini.
- Validator memeriksa pengaturan dan sumber platform, bukan isi naskah; kecocokan teks tetap diperiksa di T6 dan T7.
- Belum diuji pada cerita nyata end-to-end.
