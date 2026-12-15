Modelkan teks berikut sebagai diagram proses BPMN 2.0.

Kategori: Vending dan Pengiriman
Judul: Manajemen penyimpanan

Pertama, pesanan dibaca dari sistem manajemen pemesanan otomatis.
Kemudian, diperiksa apakah produk pertama dari pesanan tersedia dalam stok.
Jika tersedia dalam stok, maka produk tersebut diambil dari gudang.
Namun, jika tidak tersedia dalam stok, maka produk tersebut dipesan ulang dari grosir.
Perlu diperhatikan bahwa jika kedatangan produk membutuhkan waktu lebih dari 10 hari, maka denda keterlambatan pengiriman akan otomatis ditagihkan kepada grosir.
Setelah produk yang dipesan tiba, produk tersebut didaftarkan dalam sistem manajemen stok.
Terakhir, diperiksa apakah seluruh pesanan sudah siap untuk dikirim.
Jika pesanan sudah siap untuk dikirim, kurir diminta, produk dikemas secara bersamaan, lalu dikirim. Jika belum, produk berikutnya dari pesanan dipilih dan proses dimulai kembali dengan memeriksa apakah produk dalam pesanan ini tersedia dalam stok atau tidak.
