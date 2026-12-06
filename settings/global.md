# Pengaturan Global

Berlaku untuk semua cerita. Override per cerita: `stories/<id>/SETTINGS.md` (opsional; [template](../templates/SETTINGS.md)).

**Urutan:** [batas keras](../AGENTS.md#batas-keras) › batas platform dan rating (yang terendah) › `SETTINGS.md` cerita (`profil` lalu override) › berkas ini. Nilai efektif = nilai terpilih dipangkas ke batas itu. Default di atas batas dipangkas otomatis; override di atas batas ditolak (rating hanya dinaikkan penulis, K1). Muat nilai efektif dengan satu perintah: `python3 scripts/check-story.py stories/<id> --settings`.

Dua kunci khusus di `SETTINGS.md`: `- profil: <nama>` (tabel Profil) dan `- platform: <slug>` ([`platforms/<slug>.md`](../templates/PLATFORM.md), wajib bersumber resmi). Tidak ada profil atau platform yang melonggarkan batas keras.

## Skema

Pilihan berurutan dari rendah ke tinggi. Kolom Maks: batas SU / 13+ / 17+ / 21+.

### Narasi

| Kunci | Default | Pilihan | Maks | Fungsi |
|---|---|---|---|---|
| pov | orang-3-dekat | orang-1, orang-3-dekat, orang-3-jauh, orang-3-mahatahu, orang-2, bergantian | - | Sudut pandang; dekat = lensa satu tokoh per adegan |
| kala | lampau | lampau, kini | - | Kala narasi |
| register-narasi | semi-baku | baku, semi-baku, santai | - | Ragam bahasa narator |
| register-dialog | sesuai-tokoh | baku, santai, sesuai-tokoh | - | Ragam ucapan tokoh |
| tanda-dialog | petik-ganda | petik-ganda, tanda-pisah | - | Penanda ucapan |
| panjang-kalimat | campuran | pendek, campuran, panjang | - | Ritme; pendek = mendesak |
| tempo | sedang | cepat, sedang, lambat | - | Laju peristiwa |
| panjang-bab-kata | 2500 | angka 500-8000 | - | Sasaran kata per bab |
| tingkat-baca | umum | dini, anak, remaja, umum | - | Kosakata dan kerumitan kalimat; dini = pra-baca |

### Batin dan suara hati

| Kunci | Default | Pilihan | Maks | Fungsi |
|---|---|---|---|---|
| kedalaman-batin | sedang | rendah, sedang, dalam | - | Dalam = tanpa kata penyaring (merasa, tahu, ingat); emosi lewat sensasi tubuh |
| suara-hati | kursif | kursif, tanpa-tanda | - | Format pikiran langsung |
| frekuensi-batin | sedang | jarang, sedang, sering | - | Seberapa sering pikiran tokoh tampil |
| gaya-batin | terpecah | rapi, terpecah | - | Terpecah = fragmen dan pertanyaan seperti pikiran nyata |

### Bunyi

| Kunci | Default | Pilihan | Maks | Fungsi |
|---|---|---|---|---|
| onomatope | hemat | tidak, hemat, sering | - | Kuota kata tiruan bunyi; hemat = hanya di momen kunci |
| bunyi-aksi | deskriptif | tersirat, deskriptif, onomatope | - | Bentuk bunyi langkah, pintu, benda jatuh |
| tawa | campuran | tersirat, deskriptif, onomatope, campuran | - | Bentuk tawa: bahu terguncang / terkekeh / hehe |
| bunyi-latar | hemat | tidak, hemat, kaya | - | Suasana bunyi tempat |

### Indra

| Kunci | Default | Pilihan | Maks | Fungsi |
|---|---|---|---|---|
| kepadatan-sensorik | sedang | rendah, sedang, tinggi | - | Jumlah detail indra per adegan |
| indra-utama | campuran | visual, bunyi, taktil, campuran | - | Indra yang paling sering dipakai |

### Konten dewasa (dibatasi rating)

| Kunci | Default | Pilihan | Maks | Fungsi |
|---|---|---|---|---|
| adegan-seks | sensual | tidak-ada, tersirat, sensual, eksplisit | tidak-ada / tidak-ada / tersirat / eksplisit | Tersirat = fade-to-black; sensual = terlihat, detail terbatas; eksplisit = detail penuh |
| deskripsi-tubuh | jelas | tersirat, halus, jelas, eksplisit | tersirat / halus / jelas / eksplisit | Detail tubuh dan anatomi |
| istilah-anatomi | lazim | klinis, eufemisme, lazim, vulgar | eufemisme / eufemisme / lazim / vulgar | Register istilah anatomi |
| vokalisasi | deskriptif | tidak-ada, tersirat, deskriptif, onomatope | tidak-ada / tidak-ada / tersirat / onomatope | Desah, erangan, suara saat intim |
| fokus-intim | seimbang | emosi, seimbang, sensasi | - | Titik berat adegan intim |
| kekerasan | sedang | tersirat, ringan, sedang, intens, grafis | ringan / sedang / intens / grafis | Detail kekerasan |
| bahasa-kasar | sedang | bersih, ringan, sedang, kasar, bebas | bersih / ringan / kasar / bebas | Kekasaran bahasa |

## Profil

Paket siap pakai; rating cerita di `PROJECT.md` harus sama dengan rating profil. Override tambahan tetap boleh di bawah batas rating.

| Profil | Rating | Override | Fungsi |
|---|---|---|---|
| anak | SU | tingkat-baca=anak; panjang-kalimat=pendek; onomatope=sering; bunyi-aksi=onomatope; tawa=onomatope; kekerasan=tersirat; bahasa-kasar=bersih; deskripsi-tubuh=tersirat | Cerita anak: tanpa seksual dan tema dewasa; bunyi dan kalimat sederhana |
| remaja | 13+ | tingkat-baca=remaja; kekerasan=sedang; bahasa-kasar=ringan | Remaja awal; tanpa seksual |
| remaja-akhir | 17+ | tingkat-baca=remaja; adegan-seks=tersirat; vokalisasi=tersirat; kekerasan=intens; bahasa-kasar=kasar | Tema dewasa terbatas; seks tersirat |
| dewasa | 21+ | - | Dewasa; default skema (seks sensual, belum eksplisit penuh) |
| dewasa-penuh | 21+ | adegan-seks=eksplisit; deskripsi-tubuh=eksplisit; istilah-anatomi=vulgar; vokalisasi=onomatope; kekerasan=grafis; bahasa-kasar=bebas | NSFW penuh antar tokoh dewasa; hanya batas keras yang berlaku |

## Penerapan

- **Batin:** pikiran langsung: tanda kutip opsional dan umumnya dibuang, kursif lazim; pikiran tak langsung ditulis sebagai narasi biasa. `dalam`: buang kata penyaring, biarkan tokoh langsung mengalami; pikiran nyata terpecah.
- **Bunyi:** `onomatope` mengatur jumlah; `bunyi-aksi`, `tawa`, `vokalisasi` mengatur bentuk. Onomatope hanyalah satu teknik di antara deskripsi bunyi (kata kerja, perbandingan). Berlebihan jadi bertele-tele; kuat di momen kunci. Pilih kata yang cocok dengan bunyinya.
- **Anak:** kata tiruan bunyi lazim dan efektif untuk pembaca anak; kalimat pendek, kosakata sederhana, konflik tanpa detail yang menakutkan.
- **Platform:** batas kanal hanya dari kebijakan resmi terkini (URL + tanggal akses); verifikasi ulang di T7 karena aturan berubah.
- **Indra:** satu-dua detail spesifik, termasuk non-visual, lebih menghanyutkan daripada daftar umum.
- **Intim dan tubuh:** istilah anatomi mengikuti suara tokoh POV dan register narasi, konsisten sepanjang cerita. Detail tubuh melayani emosi dan sensasi tokoh POV, bukan katalog. Adegan intim mengubah hubungan atau tokoh. Persetujuan antar tokoh dewasa wajib (batas keras). Skala "panas" 1–5 di kalangan pembaca romance tidak baku dan pembaca tidak sepakat; karena itu tetapkan nilai di sini dan cantumkan peringatan konten.
- **T6:** periksa sampel adegan paling intens/keras terhadap nilai efektif.

## Dasar

Konvensi praktik profesional, bukan standar baku. Diakses 2026-12-06.

- Chicago Manual of Style via [CMOS Shop Talk](https://cmosshoptalk.com/2020/08/18/formatting-thoughts-in-fiction/): kutip pikiran opsional; pikiran tak langsung tanpa penanda.
- [Penguin Random House, skala cabai](https://penguinrandomhousebacklistvault.com/2024/06/06/romance-on-the-chili-pepper-scale/): skala 1–5 populer tetapi tidak disepakati semua pembaca.
- [Jericho Writers](https://jerichowriters.com/how-to-use-sounds-in-writing/): bunyi secukupnya; kata harus cocok dengan bunyinya.
- [Van Tol, interiority](https://www.goodreads.com/author_blog_posts/25740285-immersive-interiority-how-to-collapse-narrative-distance-to-get-emotion): kata penyaring, sensasi tubuh, pikiran terpecah.
