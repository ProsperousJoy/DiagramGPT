Tiket Nusa menjual tiket konser musik dan festival lokal. Pengunjung membeli secara daring dengan e-wallet dan masuk di gerbang dengan menunjukkan kode QR di ponsel mereka. Penyelenggara memiliki tim loket yang menangani pesanan dan tim gerbang yang memeriksa tiket pada hari acara.

Buatlah diagram kolaborasi BPMN tentang proses pembelian dan masuk antara pengunjung dan penyelenggara.

Kolam pertama, yang diberi label "Pengunjung", dimulai dengan peristiwa awal "Ingin tiket". Pengunjung melakukan tugas "Pilih tiket", lalu "Bayar lewat e-wallet", lalu tugas penerimaan "Terima e-tiket", lalu "Tunjukkan QR di gerbang", dan proses berakhir pada peristiwa akhir "Menghadiri acara".

Kolam kedua, yang diberi label "Penyelenggara", memiliki dua lajur: "Loket" dan "Petugas gerbang". Di lajur "Loket", peristiwa awal pesan "Pesanan diterima" memulai alur ke "Pesan kursi", diikuti tugas penerimaan "Terima pembayaran". Alur kemudian masuk ke gerbang paralel tanpa label yang bercabang menjadi dua jalur. Jalur pertama menuju "Buat kode QR" dan jalur kedua menuju "Perbarui denah kursi"; kedua jalur bertemu di gerbang paralel tanpa label kedua. Dari sana alur menuju tugas kirim "Kirim e-tiket" dan berakhir pada peristiwa akhir "Tiket terkirim". Di lajur "Petugas gerbang", peristiwa awal pesan "QR ditunjukkan" memulai alur ke "Pindai tiket", dan proses berakhir pada peristiwa akhir "Pengunjung diizinkan masuk".

Empat alur pesan melintasi kedua kolam. "Pilih tiket" mengirim pesan ke "Pesanan diterima". "Bayar lewat e-wallet" mengirim pesan ke "Terima pembayaran". "Kirim e-tiket" mengirim pesan ke "Terima e-tiket". "Tunjukkan QR di gerbang" mengirim pesan ke "QR ditunjukkan".
