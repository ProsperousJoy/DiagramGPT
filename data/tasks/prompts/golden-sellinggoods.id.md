Modelkan teks berikut sebagai diagram kelas UML.

Latihan ini mengajarkan Anda untuk membangun dan mengevaluasi ulang solusi Anda secara iteratif guna menangani perubahan persyaratan.
Pertama, buatlah diagram kelas untuk use case yang dijelaskan pada LANGKAH 1, dan tambahkan atribut, jenis event, FSM non-default, serta constraint jika diperlukan. Untuk setiap langkah, revisi model Anda dan tambahkan, hapus, atau ubah elemen jika diperlukan.

LANGKAH 1
Perusahaan Anda yang baru berdiri menjual barang kepada supermarket lokal. Anda ingin membuat sistem informasi sederhana untuk mencatat stok, pelanggan, dan pesanan mereka.

Ketika Anda mendaftarkan pelanggan baru, Anda memasukkan alamat dan nomor VAT mereka.

Untuk mencatat stok, Anda ingin dapat mendaftarkan produk yang Anda tawarkan serta stok terkini dari setiap produk. Pesanan pelanggan Anda terdiri dari satu atau beberapa baris pesanan, dengan setiap baris pesanan mencatat jumlah yang dipesan dari produk tertentu.

Untuk meminimalkan beban pengelolaan pembayaran dan pengiriman bagi bisnis kecil Anda, pelanggan diwajibkan membayar pesanan mereka secara penuh sebelum pesanan dikirim untuk pengiriman. Demikian pula, pesanan selalu dikirim secara utuh agar pengiriman tetap sederhana. Untuk memastikan Anda memiliki informasi yang dibutuhkan untuk pembukuan, Anda ingin mencatat kapan pesanan dibayar dan dikirim.

Pada akhir setiap hari kerja, Anda secara manual menyesuaikan tingkat stok produk dalam sistem berdasarkan pesanan yang dibuat hari itu.

LANGKAH 2

Seiring bisnis Anda berkembang, Anda mulai menawarkan produk yang lebih eksklusif yang tidak selalu tersedia. Untuk memastikan kepuasan pelanggan, Anda ingin mulai mengatur pengiriman berdasarkan baris pesanan, sehingga produk yang tersedia dapat segera dikirim dan produk yang tidak tersedia dapat dikirim kemudian.

Tentu saja, Anda perlu menyesuaikan sistem informasi Anda untuk mencatat pesanan yang dikirim sebagian, sehingga Anda dapat mencatat baris pesanan mana yang telah dikirim dan mana yang masih ada dalam daftar yang akan dikirim. Pesanan yang telah dikirim sepenuhnya juga akan ditandai agar Anda tahu bahwa pesanan tersebut dapat dihapus dari daftar pantau Anda.

LANGKAH 3

Seiring produk Anda semakin populer, Anda mulai memasok supermarket yang lebih besar. Supermarket ini terkadang memiliki beberapa gudang yang mereka gunakan untuk lokasi yang berbeda. Anda ingin mulai mencatat baik alamat kantor pusat pelanggan maupun alamat tempat pesanan dikirim.

Untuk lebih memprofesionalkan bisnis Anda, Anda ingin mengirimkan faktur kepada pelanggan untuk pesanan mereka. Pelanggan sekarang dapat memilih untuk membayar faktur secara langsung saat memesan, atau setelah pesanan dikirim. Sebuah pesanan tetap harus dibayar penuh.

LANGKAH 4

Seiring bisnis Anda berkembang, mencatat pengiriman berdasarkan baris pesanan menjadi terlalu rumit. Anda lebih memilih untuk melakukannya untuk setiap kelompok baris pesanan yang dikirim bersama.

Selain itu, Anda baru-baru ini menyadari adanya masalah dengan layanan pengiriman yang Anda gunakan, karena pelanggan telah menginformasikan bahwa beberapa pengiriman hilang atau rusak. Anda ingin mengumpulkan lebih banyak informasi tentang pengiriman untuk memutuskan apakah Anda harus beralih ke layanan pengiriman lain atau mulai mengirim sendiri. Untuk itu, Anda ingin mengetahui status setiap pengiriman (ingat bahwa pengiriman sebagian dari satu atau beberapa baris pesanan dimungkinkan). Anda ingin melacak sebuah pengiriman saat dikemas, dikirim, dan diterima oleh pelanggan.
