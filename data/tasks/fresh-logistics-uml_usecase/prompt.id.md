PT Samudra Nusantara Logistik adalah perusahaan freight forwarding fiktif dengan pusat utamanya di Surabaya, di sebelah Pelabuhan Tanjung Perak. Perusahaan ini memindahkan kargo antarpulau di Indonesia, sebagian besar lewat laut dalam kontainer, dan menjalankan truknya sendiri untuk penjemputan dan pengantaran. Pengirim memesan dan membayar kiriman, penerima menerimanya dan mengikutinya secara daring, dan staf perusahaan, sistem kepabeanan INSW dan bank pembayaran ikut serta dalam setiap langkah.

Buatlah diagram use case UML tentang "Platform Logistik", yang menampilkan aktor mana yang menggunakan use case mana dan bagaimana use case saling berhubungan.

Batas sistem adalah "Platform Logistik". Di dalamnya terdapat use case "Minta pemesanan", "Minta penawaran", "Jadwalkan penjemputan", "Tugaskan sopir dan kendaraan", "Terima dan timbang kargo", "Catat laporan kerusakan", "Buat manifes", "Ajukan pemberitahuan pabean", "Lacak kiriman", "Antarkan kiriman", "Jadwalkan ulang pengiriman", "Rekam bukti pengiriman", "Terbitkan faktur" dan "Proses pembayaran".

Aktor "Pelanggan", "Pengirim", "Penerima", "Layanan Pelanggan", "Petugas Gudang", "Dispatcher", "Sopir", "Agen Pelabuhan", "Petugas Keuangan", "Bank Pembayaran" dan "Sistem Bea Cukai INSW" ditampilkan di luar batas sistem.

"Pengirim" dan "Penerima" keduanya adalah jenis dari "Pelanggan", ditunjukkan dengan panah generalisasi yang mengarah ke "Pelanggan".

Asosiasinya adalah sebagai berikut. "Pengirim" dan "Layanan Pelanggan" keduanya berasosiasi dengan "Minta pemesanan". "Layanan Pelanggan" juga berasosiasi dengan "Minta penawaran". "Dispatcher" berasosiasi dengan "Jadwalkan penjemputan" dan dengan "Tugaskan sopir dan kendaraan". "Petugas Gudang" berasosiasi dengan "Terima dan timbang kargo", dengan "Catat laporan kerusakan" dan dengan "Buat manifes". "Agen Pelabuhan" dan "Sistem Bea Cukai INSW" keduanya berasosiasi dengan "Ajukan pemberitahuan pabean".

"Pengirim" dan "Penerima" keduanya berasosiasi dengan "Lacak kiriman". "Sopir" berasosiasi dengan "Antarkan kiriman" dan dengan "Rekam bukti pengiriman". "Penerima" juga berasosiasi dengan "Antarkan kiriman". "Petugas Keuangan" berasosiasi dengan "Terbitkan faktur" dan dengan "Proses pembayaran". "Bank Pembayaran" dan "Pengirim" keduanya berasosiasi dengan "Proses pembayaran".

Relasi include adalah sebagai berikut. "Minta pemesanan" menyertakan "Minta penawaran", sehingga setiap pemesanan memerlukan penawaran. "Jadwalkan penjemputan" menyertakan "Tugaskan sopir dan kendaraan". "Antarkan kiriman" menyertakan "Rekam bukti pengiriman". Dalam setiap kasus, panah mengarah dari use case yang menyertakan ke use case yang disertakan.

Terdapat dua relasi extend. "Catat laporan kerusakan" memperluas "Terima dan timbang kargo", karena mencatat laporan kerusakan adalah tambahan opsional untuk penerimaan kargo. "Jadwalkan ulang pengiriman" memperluas "Antarkan kiriman", karena penjadwalan ulang hanya terjadi ketika pengantaran tidak bisa dilakukan. Dalam setiap kasus, panah mengarah dari use case yang memperluas ke use case dasar.
