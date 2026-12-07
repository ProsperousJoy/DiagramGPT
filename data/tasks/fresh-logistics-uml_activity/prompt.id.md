PT Samudra Nusantara Logistik adalah perusahaan freight forwarding fiktif dengan pusat utamanya di Surabaya, di sebelah Pelabuhan Tanjung Perak. Perusahaan ini memindahkan kargo antarpulau di Indonesia, sebagian besar lewat laut dalam kontainer, dan menjalankan truknya sendiri untuk penjemputan dan pengantaran. Dispatcher, sopir, petugas gudang dan agen pelabuhan semuanya adalah karyawan perusahaan.

Buatlah diagram aktivitas UML tentang cara pemesanan kargo diproses, dari permintaan pemesanan yang diterima sampai kiriman ditutup. Aktivitas dibagi menjadi lima partisi: "Layanan Pelanggan", "Gudang", "Dispatch", "Agen Pelabuhan" dan "Keuangan".

Aktivitas dimulai dari simpul awal di dalam partisi "Layanan Pelanggan". Aliran menuju aksi "Terima pemesanan", lalu aksi "Siapkan penawaran", lalu sebuah keputusan. Jika keputusan bernilai "ditolak", aliran menuju simpul akhir aliran "Pemesanan dibatalkan". Jika bernilai "diterima", aliran menuju aksi "Buat kiriman", yang masih berada di "Layanan Pelanggan".

Dari "Buat kiriman", aliran menuju aksi "Tugaskan sopir dan kendaraan" di partisi "Dispatch", lalu aksi "Jemput kargo" di partisi yang sama, lalu aksi "Timbang dan terima kargo" di partisi "Gudang".

Setelah penimbangan, diambil sebuah keputusan di partisi "Gudang". Jika kargo "rusak", aliran menuju aksi "Catat laporan kerusakan" di "Gudang", lalu ke aksi "Beri tahu pengirim", yang berada di "Layanan Pelanggan". Jika kargo "utuh", aliran langsung menuju simpul penggabungan di partisi "Gudang". Aliran dari "Beri tahu pengirim" juga masuk ke simpul penggabungan itu.

Dari simpul penggabungan, aliran menuju percabangan di partisi "Gudang" yang memecah aktivitas menjadi dua cabang paralel. Satu cabang menuju aksi "Gabungkan paket" di "Gudang". Cabang lainnya menuju aksi "Pesan ruang kapal" di partisi "Agen Pelabuhan". Kedua cabang bertemu di simpul penyatuan di partisi "Agen Pelabuhan", lalu aliran menuju aksi "Buat manifes", yang berada di "Gudang".

Aksi "Buat manifes" memiliki aliran kendali ke simpul penggabungan di partisi "Agen Pelabuhan", dan juga memiliki aliran objek ke simpul objek "Manifes", yang berada di "Gudang". Objek "Manifes" memiliki aliran objek ke aksi "Ajukan pemberitahuan pabean" di "Agen Pelabuhan". Simpul penggabungan di "Agen Pelabuhan" juga memiliki aliran kendali ke "Ajukan pemberitahuan pabean", sehingga pemberitahuan dicapai dari jalur manifes maupun jalur pertanyaan.

Setelah pemberitahuan, diambil sebuah keputusan di partisi "Agen Pelabuhan". Jika status bea cukai "lolos", aliran menuju aksi "Kirim kargo ke hub tujuan" di "Agen Pelabuhan". Jika statusnya "ditanyakan", aliran menuju aksi "Jawab pertanyaan bea cukai" di "Agen Pelabuhan", dan dari sana kembali ke simpul penggabungan sebelum "Ajukan pemberitahuan pabean".

Aksi "Kirim kargo ke hub tujuan" memiliki aliran kendali ke simpul penggabungan di partisi "Dispatch", yang mengarah ke aksi "Antar ke penerima", juga di "Dispatch". Setelah pengantaran, diambil sebuah keputusan. Jika penerima "terkirim", aliran menuju aksi "Rekam bukti pengiriman" di "Dispatch". Jika penerima "tidak ada", aliran menuju aksi "Jadwalkan ulang pengiriman", juga di "Dispatch", dan dari sana kembali ke simpul penggabungan sebelum "Antar ke penerima".

Aksi "Rekam bukti pengiriman" memiliki aliran objek ke simpul objek "Bukti pengiriman" di "Dispatch", dan objek itu memiliki aliran objek ke aksi "Terbitkan faktur" di partisi "Keuangan". Dari "Terbitkan faktur", aliran kendali menuju aksi "Terima pembayaran", juga di "Keuangan", dan aktivitas berakhir pada simpul akhir aktivitas "Kiriman ditutup" di "Keuangan".
