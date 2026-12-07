Universitas Cahaya Nusantara (UCN) menerima pendaftaran daring dan pembayaran dengan rekening virtual melalui PMB portal. Buatlah diagram sekuens UML dari pendaftaran, mulai dari pengiriman hingga nomor induk mahasiswa, dengan pesan ditampilkan secara berurutan.

Partisipannya adalah aktor "Calon mahasiswa", "Staf PMB", "Dosen penilai", dan "Petugas keuangan", serta lifeline "PMB Portal", "Gerbang pembayaran", "Bank", "SIAKAD", dan "PDDikti".

Pesan berjalan dengan urutan berikut. (1) "Calon mahasiswa" mengirim "Kirim formulir pendaftaran" ke "PMB Portal". (2) Portal mengirim "Minta rekening virtual" ke "Gerbang pembayaran", yang mengirim "Membuat rekening virtual" ke "Bank" (3). Bank membalas "Nomor VA" (4) ke gerbang, yang meneruskan "Nomor VA" (5) kembali ke portal. (6) Portal membalas "Instruksi pembayaran" kepada calon mahasiswa. (7) Calon mahasiswa mengirim "Transfer biaya" secara asinkron ke bank. (8) Bank mengirim "notifikasi pembayaran" ke gerbang, yang mengirim "Pembayaran dikonfirmasi" (9) ke portal. (10) Portal mengirim "Catatan pembayaran" secara asinkron ke "Petugas keuangan".

Kemudian (11) "Staf PMB" mengirim "Periksa dokumen" ke portal, dan (12) portal mengirim "Tinjau permohonan" ke "Dosen penilai". (13) Dosen membalas "Masukkan nilai" ke portal. (14) Calon mahasiswa mengirim "Daftar ulang" ke portal, yang mengirim "Buat data mahasiswa" (15) ke "SIAKAD". SIAKAD membalas "NIM" (16) ke portal, dan terakhir (17) mengirim "Laporkan data mahasiswa" secara asinkron ke "PDDikti".

Fragmen alternatif "pembayaran dikonfirmasi" membingkai pertukaran pesan pembayaran, dan fragmen perulangan "setiap dokumen" membingkai verifikasi dokumen.
