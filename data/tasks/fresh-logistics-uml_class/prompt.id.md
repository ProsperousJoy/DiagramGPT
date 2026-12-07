PT Samudra Nusantara Logistik adalah perusahaan freight forwarding fiktif dengan pusat utamanya di Surabaya, di sebelah Pelabuhan Tanjung Perak. Perusahaan ini memindahkan kargo antarpulau di Indonesia, sebagian besar lewat laut dalam kontainer, dan menjalankan truknya sendiri untuk penjemputan dan pengantaran. Perusahaan menyimpan data pelanggan, kiriman, paket, manifes, kendaraan, rute, faktur, pembayaran dan peristiwa pelacakan, serta bekerja sama dengan perusahaan pelayaran, sistem kepabeanan dan kurir mitra.

Buatlah diagram kelas UML tentang informasi yang disimpan perusahaan untuk freight forwarding dan kelas-kelas yang bekerja dengannya, termasuk antarmuka pembayaran dan adapter yang mengimplementasikannya.

Kelas abstrak "Pihak" adalah konsep umum tentang orang atau perusahaan dalam suatu transaksi. Dua kelas diturunkan darinya: "Pelanggan" dan "Karyawan" keduanya adalah jenis dari "Pihak", ditunjukkan dengan panah generalisasi yang mengarah ke "Pihak". Kelas "Karyawan" selanjutnya digeneralisasi oleh empat kelas: "Sopir", "Dispatcher", "Petugas Gudang" dan "Agen Pelabuhan". Masing-masing adalah jenis karyawan.

Kelas "Kiriman" adalah kelas utama. Dua kelas khusus berasal darinya: "Kiriman Laut" dan "Kiriman Udara" keduanya adalah jenis dari "Kiriman", dengan panah generalisasi yang mengarah ke "Kiriman".

"Kiriman" tersusun dari "Paket", artinya paket menjadi milik tepat satu kiriman dan ikut terhapus bersamanya, berlabel "berisi". "Kiriman" juga tersusun dari "Peristiwa Pelacakan", berlabel "mencatat", dan dari "Bukti Pengiriman", berlabel "dikonfirmasi oleh".

"Faktur" tersusun dari "Baris Faktur", berlabel "memiliki". Jadi baris faktur hanya ada sebagai bagian dari faktur.

"Manifes" mengagregasi "Kiriman", berlabel "mengelompokkan". Jadi manifes mengelompokkan kiriman, tetapi kiriman dapat ada tanpa manifes. "Gudang" mengagregasi "Petugas Gudang", berlabel "mempekerjakan", sehingga gudang mengelompokkan petugasnya tanpa memilikinya.

Beberapa asosiasi menghubungkan objek bisnis. "Pelanggan" berasosiasi dengan "Kiriman", berlabel "memesan", dan dengan "Penawaran", berlabel "meminta". "Penawaran" berasosiasi dengan "Kiriman", berlabel "mengarah ke". "Kiriman" berasosiasi dengan "Faktur", berlabel "ditagih oleh". "Faktur" berasosiasi dengan "Pembayaran", berlabel "dilunasi oleh". "Kiriman" juga berasosiasi dengan "Pemberitahuan Pabean", berlabel "diloloskan oleh", dan dengan enumerasi "Status Kiriman", berlabel "berstatus". "Agen Pelabuhan" berasosiasi dengan "Pemberitahuan Pabean", berlabel "mengajukan".

"Manifes" berasosiasi dengan "Kendaraan", berlabel "diangkut oleh", dan dengan "Rute", berlabel "mengikuti". "Sopir" berasosiasi dengan "Kendaraan", berlabel "mengemudikan". "Dispatcher" berasosiasi dengan "Manifes", berlabel "merencanakan". "Kiriman Laut" berasosiasi dengan "Perusahaan Pelayaran", berlabel "berlayar dengan". "Kiriman" berasosiasi dengan "Kurir Mitra", berlabel "diserahkan kepada", dan dengan "Gudang", berlabel "diterima di".

Bagian pembayaran berada di sisi kanan. Antarmuka "Layanan Pembayaran" diwujudkan oleh kelas "Adapter Pembayaran Bank", sehingga adapter mengimplementasikan antarmuka tersebut. Kelas "Pembayaran" memiliki ketergantungan berlabel "menggunakan" terhadap antarmuka "Layanan Pembayaran".
