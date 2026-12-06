# wf-story

Workflow agen AI untuk membuat cerita dari nol sampai paket publikasi: efisien, hemat konteks, dan terukur terhadap target pembaca.

Tidak ada batasan jenis atau genre. Pembatasnya adalah target pembaca (usia/rating, selera mayoritas) dan [batas keras](AGENTS.md#batas-keras). Contoh: cerita dewasa dengan banyak adegan dewasa ditargetkan 21+ dan ditulis untuk pembaca dewasa.

## Mulai

1. Salin prompt dari [`prompts/start.md`](prompts/start.md), isi premis dan target, kirim ke agen yang punya akses repo.
2. Agen membuat `stories/YYYYMMDD-HHmmss-slug/` dan menjalankan [`WORKFLOW.md`](WORKFLOW.md) tahap demi tahap.
3. Penulis memutuskan di 4 titik: konsep, bible+outline, naskah akhir, paket rilis.

## Isi

| Berkas | Fungsi |
|---|---|
| [`AGENTS.md`](AGENTS.md) | Aturan agen dan batas keras |
| [`WORKFLOW.md`](WORKFLOW.md) | Tahap T0–T7, gerbang, loop per bab |
| [`docs/target.md`](docs/target.md) | Target, selera mayoritas, matriks rating |
| [`settings/global.md`](settings/global.md) | Pengaturan global, profil (anak, remaja, dewasa, dewasa-penuh), batas platform; override per cerita di `SETTINGS.md` |
| [`QUALITY.md`](QUALITY.md) | Tingkat isu dan daftar periksa |
| [`templates/`](templates/) | 9 template starter |
| [`scripts/`](scripts/) | `check-repo.py` (QA workflow), `check-story.py` (QA naskah) |
| [`qa/`](qa/) | Laporan QA bertanggal |

## QA

```bash
python3 scripts/check-repo.py                      # tautan, template, anggaran ukuran
python3 scripts/check-story.py stories/<folder>    # kelengkapan, placeholder, rating
```
