# Target, Selera Mayoritas, dan Rating

Isi bagian "Target" di `PROJECT.md` pada T0. Semua keputusan konten diuji terhadapnya.

## Profil target

- **Pembaca:** usia, minat, kebiasaan baca, bahasa, wilayah.
- **Rating:** SU / 13+ / 17+ / 21+ (tabel di bawah). Ditetapkan penulis.
- **Kanal:** platform/penerbit yang dituju, bila diketahui.
- **Kontrak pembaca (maks 5 baris):** janji genre, konvensi yang dipenuhi atau sengaja dilanggar, tempo, bentuk hook per bab, payoff dan akhir yang diharapkan.

## Selera mayoritas

Pakai konvensi genre yang dikenal pembaca target sebagai default: trope, tempo, panjang bab, jenis akhir. Menyimpang boleh bila disengaja dan dicatat sebagai keputusan. Klaim tren, pasar, atau popularitas hanya dari riset bersumber (URL + tanggal akses); bila tidak diriset, tulis `belum diriset`.

## Matriks rating

Label internal untuk menyelaraskan isi dengan target. Bukan klasifikasi resmi. Nilai operasional per rating (batas tiap pengaturan) ada di [`settings/global.md`](../settings/global.md).

| Rating | Seks | Kekerasan | Bahasa dan tema |
|---|---|---|---|
| SU | Tidak ada | Ringan, tanpa detail | Bersih; tema berat disentuh halus |
| 13+ | Romansa tanpa seksual | Sedang, konsekuensi jelas | Kasar ringan; tema berat tanpa detail grafis |
| 17+ | Tersirat atau fade-to-black | Intens, detail terbatas | Kasar; narkoba, trauma, dan tema gelap dengan konteks |
| 21+ | Eksplisit, hanya antar tokoh dewasa yang konsensual | Grafis | Tanpa batas bahasa; tema gelap penuh sesuai brief |

Seks hanya pernah melibatkan tokoh dewasa, pada rating apa pun. Rating menentukan tingkat eksplisit, bukan siapa yang boleh terlibat.

## Skenario umum

| Kebutuhan | Rating | Atur di `SETTINGS.md` |
|---|---|---|
| Cerita anak (tanpa unsur dewasa) | SU | `- profil: anak` |
| Remaja, batas tertentu | 13+ atau 17+ | `- profil: remaja` / `remaja-akhir` |
| Dewasa | 21+ | `- profil: dewasa` |
| NSFW penuh | 21+ | `- profil: dewasa-penuh` |
| Terbit di platform tertentu | sesuai target | `- platform: <slug>` (batas dari kebijakan resmi) |

"Tanpa batasan" berarti tanpa batas selain batas keras di `AGENTS.md`; batas keras tidak dapat dimatikan oleh profil apa pun.

## Cerita dewasa (21+)

Cerita dengan banyak adegan dewasa ditargetkan 21+. Sebelum menulis adegan eksplisit pastikan:

1. Rating 21+ dinyatakan penulis di `PROJECT.md`.
2. Setiap tokoh terlibat tercatat dewasa (usia jelas) di `BIBLE.md`.
3. Persetujuan antar tokoh jelas; kekerasan seksual tidak diperlakukan sebagai erotika.
4. Adegan mengubah hubungan, tokoh, atau alur; bukan pengulangan tanpa perubahan.

Tingkat eksplisit diatur `adegan-seks`, `deskripsi-tubuh`, `istilah-anatomi`, dan `vokalisasi` (default dipangkas rating; naikkan lewat `SETTINGS.md`). Cek ulang isi aktual terhadap rating di T6. Bila ada adegan melampaui rating: turunkan intensitas, atau naikkan rating dengan persetujuan penulis.

## Peringatan konten dan klasifikasi

Daftar peringatan spesifik (seks eksplisit, kekerasan grafis, bunuh diri, kecanduan, dll.) sedikit spoiler. Aturan klasifikasi dan batas usia berbeda per wilayah dan kanal; verifikasi dari sumber resmi kanal/wilayah sebelum rilis, jangan dari ingatan.
