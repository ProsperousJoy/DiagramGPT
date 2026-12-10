Buatlah diagram kelas UML untuk sebuah toko musik digital. Toko ini menjual lagu secara satuan, menyimpan katalog artis dan album, dan memungkinkan pelanggan membuat daftar putar.

Setiap "Artis" dapat memiliki banyak catatan "Album", dan setiap "Album" dimiliki oleh satu "Artis". Setiap "Lagu" berada di satu "Album" dan memiliki nama, komposer, panjang dalam milidetik, ukuran file, dan harga satuan. Setiap "Lagu" termasuk dalam satu "Genre" dan memiliki satu "Jenis Media" (misalnya format file audio). Setiap "Genre" dan "Jenis Media" memiliki nama.

Daftar putar terhubung dengan lagu melalui relasi "Daftar Putar Lagu": setiap "Daftar Putar" memuat banyak catatan "Lagu", dan setiap "Lagu" dapat berada dalam banyak catatan "Daftar Putar". Sebuah "Daftar Putar" memiliki nama.

Setiap "Faktur" adalah penjualan kepada satu "Pelanggan" dan memiliki tanggal, alamat penagihan, kota dan negara penagihan, serta total. Setiap "Baris Faktur" adalah satu baris dari sebuah "Faktur": ia mengacu pada satu "Faktur" dan satu "Lagu", serta menyimpan harga satuan dan jumlah.

Setiap "Pelanggan" memiliki nama, perusahaan, alamat, telepon, dan email. Setiap "Pelanggan" dilayani oleh satu "Karyawan" sebagai dukungan. Setiap "Karyawan" memiliki nama, jabatan, tanggal lahir, tanggal masuk kerja, dan alamat, serta dapat melapor kepada satu "Karyawan" lain, yang menjadi atasannya.
