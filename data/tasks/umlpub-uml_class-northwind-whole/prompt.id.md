Buatlah diagram kelas UML untuk sebuah perusahaan dagang yang mengimpor makanan khusus, membelinya dari pemasok, dan menjualnya kepada pelanggan bisnis. Stafnya menerima pesanan dan pengirimannya dilakukan oleh jasa pengiriman independen.

Setiap "Produk" memiliki nama, jumlah per unit, harga satuan, stok, dan tingkat pemesanan ulang, serta termasuk dalam satu "Kategori" (kategori memiliki nama dan deskripsi). Setiap "Produk" juga dipasok oleh satu "Pemasok". Seorang "Pemasok" memiliki nama perusahaan, nama kontak, alamat, telepon, dan halaman beranda.

Setiap "Pesanan" memiliki tanggal pesan, tanggal yang diminta, tanggal kirim, dan biaya pengiriman, serta dibuat oleh satu "Pelanggan". Setiap "Pesanan" ditangani oleh satu "Karyawan" dan dikirim oleh satu "Jasa Pengiriman", yang memiliki nama perusahaan dan nomor telepon. Setiap "Detail Pesanan" adalah satu baris dari sebuah "Pesanan": ia mengacu pada satu "Pesanan" dan satu "Produk", serta menyimpan harga satuan, jumlah, dan diskon.

Setiap "Pelanggan" memiliki nama perusahaan, nama kontak, alamat, kota, negara, dan telepon. Pelanggan dapat dikelompokkan berdasarkan jenis: relasi "pelanggan_demografi_pelanggan" menghubungkan setiap "Demografi Pelanggan" dengan banyak catatan "Pelanggan", dan setiap "Pelanggan" dapat memiliki beberapa jenis demografi. Sebuah "Demografi Pelanggan" memiliki deskripsi.

Setiap "Karyawan" memiliki nama depan dan nama belakang, jabatan, tanggal lahir, tanggal masuk kerja, dan alamat, serta dapat melapor kepada satu "Karyawan" lain, yang menjadi atasannya. Karyawan ditugaskan ke wilayah penjualan melalui relasi "karyawan_wilayah": setiap "Wilayah" terhubung dengan banyak catatan "Karyawan", dan setiap "Karyawan" mencakup beberapa wilayah. Setiap "Wilayah" memiliki deskripsi dan termasuk dalam satu "Region".

Setiap catatan "Negara Bagian AS" memuat nama negara bagian AS, singkatan, dan region. Kelas ini tidak memiliki relasi ke kelas lain.
