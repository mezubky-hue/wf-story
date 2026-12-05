# Prompt: memulai proyek novel

> **Template pasif, bukan instruksi untuk dijalankan saat dibaca.** AI tidak boleh memulai proyek hanya karena file ini ditemukan atau dibuka. Salin teks pada bagian “Prompt siap salin”, lengkapi isian, lalu kirim secara eksplisit kepada AI yang memiliki akses ke repository.

## Cara pakai

Isi premis dan informasi yang sudah diketahui. Jika belum tahu jawabannya, biarkan `[belum ditentukan]`. Jalankan prompt ini untuk memulai **satu** proyek cerita. Untuk novel lain, gunakan prompt lagi agar folder dan catatan setiap cerita tetap terpisah.

## Prompt siap salin

```text
Saya ingin memulai proyek cerita baru di repository ini. Gunakan AGENTS.md, WORKFLOW.md, QUALITY-STANDARD.md, docs/idea-scoring.md, dan template di templates/. Kerjakan hanya tahap intake dan ideasi; keputusan kreatif tetap milik saya.

Premis/topik awal (pertahankan kata-kata asli):
[Tuliskan premis, gambaran, tokoh, situasi, atau pertanyaan awal.]

Jenis cerita/genre (jika diketahui):
[Genre tunggal, campuran, atau belum ditentukan.]

Bahasa:
[Bahasa atau belum ditentukan.]

Pembaca sasaran (jika diketahui):
[Usia/pasar/wilayah atau belum ditentukan.]

Format/panjang (jika diketahui):
[Novel, novella, serial, lain, atau belum ditentukan.]

Nada, tema, referensi abstrak, serta hal yang ingin ada:
[Isi yang diketahui. Jangan meminta imitasi gaya penulis hidup.]

Batas konten dan materi yang harus dihindari:
[Isi yang diketahui atau belum ditentukan.]

Konteks, bahan, dan batasan lain:
[Hanya informasi nyata; jangan mengarang akses, riset, atau fakta.]

Kerjakan:
1. Periksa instruksi repository dan pastikan ini proyek baru, bukan kelanjutan. Jika ada kemungkinan konflik dengan proyek yang ada, jangan menebak; minta saya menentukan proyek.
2. Buat folder baru stories/YYYYMMDD-HHmmss-slug/ memakai timestamp UTC. Jangan menimpa folder yang ada; gunakan akhiran angka terkecil yang belum dipakai jika slug bertabrakan.
3. Buat artefak intake menggunakan template: 00-project.md, 01-brief.md, 02-idea-bank.md, dan 03-decision-log.md. Simpan premis asli secara terpisah dari interpretasi, asumsi, usulan, dan hal TBD.
4. Jika premis terlalu samar untuk menghasilkan opsi yang bermakna atau batas penting belum jelas, catat apa yang belum diketahui dan tanyakan hanya klarifikasi yang benar-benar diperlukan sebelum menghasilkan batch.
5. Jika informasi cukup, buat batch pertama berisi 12 konsep novel yang berbeda secara substantif, simpan sebagai idea-batches/batch-01.md. Gunakan ID B01-I01 dan seterusnya. Bedakan konsep melalui konflik, pilihan tokoh, taruhan, dunia, atau mesin naratif—bukan variasi kosmetik.
6. Untuk tiap konsep, tulis judul kerja, logline, konflik/taruhan, potensi karakter/tema, kecocokan pembaca/genre bila diketahui, skor per dimensi beserta alasan, total berbobot atau status sementara bila ada TBD, asumsi/risiko, dan status 🟡 DIPERTIMBANGKAN. Badge rekomendasi opsional bukan keputusan saya. Ikuti persis rubrik docs/idea-scoring.md.
7. Perbarui 02-idea-bank.md sebagai indeks dan 03-decision-log.md sebagai rekam keputusan/asumsi. Jangan tandai ide sebagai terpilih atau ditolak tanpa pernyataan eksplisit saya.
8. Jangan memilih konsep untuk saya, menetapkan kanon, membuat story bible/outline/bab, atau melanjutkan tahap berikutnya sebelum saya memilih secara eksplisit.
9. Setelah batch selesai, laporkan folder dan berkas yang dibuat, jumlah ide, dasar penilaian, rekomendasi dan ketidakpastian, lalu minta saya memilih ID, meminta revisi/penggabungan, atau menolak batch dan meminta batch baru. Berhenti setelah meminta keputusan.

Jangan mengarang data pasar, tren, klaim kebaruan, riset, atau umpan balik pembaca. Untuk konten seksual, pastikan tokoh dewasa dan status kedewasaannya jelas; jangan gunakan label 21+ sebagai klasifikasi otomatis. Jangan mengirim materi ke layanan eksternal.
```
