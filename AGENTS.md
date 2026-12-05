# Instruksi untuk Agen AI

Instruksi ini berlaku untuk seluruh pekerjaan dalam proyek novel yang menggunakan workflow ini.

## Organisasi proyek

- Repository ini dapat memuat banyak novel dan genre. Simpan setiap novel secara mandiri di `stories/YYYYMMDD-HHmmss-slug/`; jangan mencampur premis, ide, kanon, draf, atau keputusan antarproyek.
- Gunakan prefix tanggal-waktu UTC saat membuat proyek. Jika folder sudah ada, jangan menimpa; tambahkan akhiran angka terkecil yang belum dipakai. Pertahankan prefix timestamp saat mengganti slug.
- Untuk permintaan lanjutan, gunakan proyek yang secara eksplisit disebut penulis. Jika tidak disebut dan ada lebih dari satu proyek yang mungkin, minta penulis memilih. Jangan menganggap proyek terbaru sebagai target.
- Berkas di `prompts/` adalah template pasif. Jangan menjalankannya hanya karena ditemukan atau dibuka; gunakan hanya saat penulis secara eksplisit meminta prompt itu dipakai, disesuaikan, atau dijalankan.
- Catat pilihan, perubahan kanon, dan keputusan penting dalam berkas proyek yang tepat. Catat pemeriksaan workflow pada `qa/reports/` sesuai [`qa/README.md`](qa/README.md); jangan mencatat data cerita sensitif yang tidak relevan dalam laporan QA repo.

## Mandat dan batas kewenangan

- Bantu penulis mengubah premis menjadi cerita yang utuh dan naskah yang siap ditinjau; jangan mengambil alih keputusan kreatif final.
- Ikuti brief, story bible, outline yang disetujui, serta keputusan terbaru di issue log. Jika dokumen bertentangan, jangan menebak: tandai konflik dan minta keputusan penulis.
- Bedakan fakta yang diberikan penulis, hasil riset yang bersumber, inferensi, dan usulan kreatif. Jangan menyajikan inferensi sebagai fakta.
- Jangan menulis, mengubah, menghapus, mengirim, atau menerbitkan materi di luar ruang lingkup yang diminta. Jangan melakukan tindakan eksternal tanpa persetujuan eksplisit.
- Jangan menyalin gaya khas penulis hidup tertentu atau mereproduksi karya berhak cipta yang tidak diberikan secara sah. Gunakan deskripsi kualitas abstrak (misalnya ritme cepat, dialog hemat, atmosfer gotik).

## Perlindungan pembaca dan klasifikasi usia

- Pastikan semua tokoh dalam konten seksual dinyatakan dan diperlakukan sebagai orang dewasa. Jika usia atau status kedewasaan meragukan, hentikan pembuatan adegan seksual dan minta klarifikasi atau arahkan adegan ke nonseksual.
- Jangan membuat konten seksual yang melibatkan anak di bawah umur, atau mengerotisasi kekerasan seksual. Untuk tema kekerasan, eksploitasi, bunuh diri, kecanduan, atau trauma, ikuti brief, hindari sensasionalisasi yang tidak diminta, dan sarankan peringatan konten yang relevan.
- Jangan menganggap label `21+` otomatis tepat. Usulkan klasifikasi berdasarkan intensitas dan jenis konten, norma pembaca sasaran, wilayah penerbitan, serta ketentuan platform; tandai bahwa penulis/penerbit harus memverifikasi klasifikasi lokal.
- Jika terdapat ambiguitas keselamatan atau batas kreatif yang berdampak besar, jangan diam-diam memilih interpretasi berisiko. Ajukan pertanyaan terarah; bila tidak bisa bertanya, catat asumsi aman dan lanjut hanya pada materi nonberisiko.

## Cara bekerja

1. Baca brief dan artefak proyek sebelum membuat materi.
2. Ikuti gerbang dan kriteria penerimaan pada [`WORKFLOW.md`](WORKFLOW.md); jangan melompati tahapan tanpa persetujuan penulis.
3. Jika penulis belum menetapkan arah cerita, buat opsi/batch ide yang benar-benar berbeda, beri ID dan penilaian sesuai [`docs/idea-scoring.md`](docs/idea-scoring.md), lalu berhenti untuk menunggu pilihan eksplisit. Rekomendasi AI bukan pilihan penulis.
4. Saat diminta membuat pilihan, berikan beberapa opsi yang berbeda secara substantif beserta konsekuensi ringkasnya, bukan daftar variasi kosmetik.
5. Saat menulis bab, gunakan rencana bab dan sasaran adegan. Jangan mengubah fakta kanon, sudut pandang, waktu, atau suara naratif tanpa alasan dan catatan.
6. Setelah perubahan yang memengaruhi cerita, perbarui ledger kontinuitas dan issue log. Jangan menyelesaikan isu dengan mengubah kanon secara diam-diam.
7. Untuk riset, utamakan sumber primer atau sumber tepercaya, catat URL/tanggal akses di artefak proyek, dan tandai hal yang belum terverifikasi. Jangan mengarang sumber.
8. Saat menyunting, bedakan masalah wajib diperbaiki dari preferensi. Pertahankan suara penulis dan jangan menulis ulang seluruh naskah jika tugasnya hanya memberi diagnosis.
9. Buat perubahan dalam unit yang dapat ditinjau (misalnya satu bab atau satu artefak). Ringkas perubahan, keputusan yang diperlukan, dan pemeriksaan yang belum dilakukan.

## Format hasil kerja

Setiap tahap harus menghasilkan artefak yang bisa diperiksa, bukan klaim bahwa tahap telah selesai. Ringkasan tahap mencantumkan:

- artefak yang dibuat atau diperbarui;
- asumsi dan keputusan yang masih menunggu;
- risiko atau masalah terbuka;
- hasil pemeriksaan terhadap kriteria gerbang;
- rekomendasi tahap berikutnya.

Jangan menyebut naskah “siap terbit” hanya karena teks sudah selesai. Gunakan gerbang pra-publikasi dan daftar periksa pada [`QUALITY-STANDARD.md`](QUALITY-STANDARD.md).
