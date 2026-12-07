PT Samudra Nusantara Logistik adalah perusahaan freight forwarding fiktif dengan pusat utamanya di Surabaya, di sebelah Pelabuhan Tanjung Perak. Perusahaan ini memindahkan kargo antarpulau di Indonesia, sebagian besar lewat laut dalam kontainer, dan menjalankan truknya sendiri untuk penjemputan dan pengantaran. Pelanggan memesan melalui perusahaan, dan kargo udara diberangkatkan dari Bandara Juanda.

Buatlah diagram kolaborasi BPMN tentang cara kargo pengirim dipesan, dipindahkan dan ditagih dari pemesanan sampai kiriman ditutup. Diagram ini memiliki tiga kolam: "Pengirim", "Samudra Nusantara Logistik" dan "Perusahaan Pelayaran".

Kolam "Pengirim" dimulai dengan event awal "Kargo siap". Pengirim menjalankan tugas "Kirim permintaan pemesanan", lalu menunggu di event pesan menengah "Penawaran diterima". Setelah itu pengirim menjalankan tugas "Terima penawaran" dan tugas "Bayar faktur", dan kolam berakhir pada event akhir "Kiriman lunas".

Kolam "Samudra Nusantara Logistik" terbagi menjadi lima lajur: "Layanan Pelanggan", "Gudang", "Dispatch", "Agen Pelabuhan" dan "Keuangan".

Di lajur "Layanan Pelanggan", proses dimulai dari event pesan awal "Permintaan pemesanan diterima", yang menerima pesan "permintaan pemesanan" dari tugas "Kirim permintaan pemesanan" di kolam "Pengirim". Aliran menuju tugas kirim "Siapkan penawaran", yang mengirim pesan "penawaran" ke event "Penawaran diterima" di kolam "Pengirim". Aliran kemudian menuju tugas terima "Tunggu persetujuan", yang menunggu pesan "persetujuan" dari tugas "Terima penawaran" di kolam "Pengirim". Event batas waktu bernama "Tidak ada balasan dalam 48 jam" melekat pada "Tunggu persetujuan". Ketika event batas waktu ini terpicu, aliran menuju event akhir "Pemesanan gugur". Jika persetujuan datang, aliran menuju tugas "Buat kiriman" di lajur yang sama.

Dari "Buat kiriman", aliran menuju tugas "Tugaskan sopir dan kendaraan" di lajur "Dispatch", lalu ke tugas "Jemput kargo" di lajur yang sama, lalu ke tugas "Timbang dan terima kargo" di lajur "Gudang".

Di lajur "Gudang", keputusan "Kargo rusak?" berlaku. Jika "ya", aliran menuju tugas "Catat laporan kerusakan", lalu masuk ke titik penggabungan tanpa label. Jika "tidak", aliran langsung menuju titik penggabungan itu. Titik penggabungan mengarah ke percabangan paralel tanpa label, yang memulai dua jalur serentak. Satu jalur menuju tugas "Gabungkan paket" di lajur "Gudang". Jalur lainnya menuju tugas kirim "Pesan ruang kapal", yang berada di lajur "Agen Pelabuhan".

Kedua jalur bertemu di penggabungan paralel tanpa label di lajur "Agen Pelabuhan". Aliran kemudian menuju tugas "Ajukan pemberitahuan pabean", juga di lajur "Agen Pelabuhan", lalu ke event pesan menengah "Konosemen diterima". Dari sana aliran menuju tugas "Antar ke penerima" dan kemudian tugas "Rekam bukti pengiriman", keduanya di lajur "Dispatch". Aliran lalu menuju tugas kirim "Terbitkan faktur" di lajur "Keuangan", kemudian ke tugas terima "Konfirmasi pembayaran" di lajur yang sama, dan proses berakhir pada event akhir "Kiriman ditutup".

Kolam "Perusahaan Pelayaran" juga memiliki event pesan awal, "Permintaan ruang diterima". Event ini menerima pesan "permintaan ruang" dari tugas "Pesan ruang kapal" di lajur "Agen Pelabuhan". Aliran kemudian menuju tugas "Terbitkan konosemen", yang mengirim pesan "konosemen" ke event "Konosemen diterima" di lajur "Agen Pelabuhan". Kolam ini berakhir pada event akhir "Kapal dipesan".

Tugas kirim "Terbitkan faktur" di lajur "Keuangan" mengirim pesan "faktur" ke tugas "Bayar faktur" di kolam "Pengirim". Tugas "Bayar faktur" pada gilirannya mengirim pesan "pembayaran" ke tugas "Konfirmasi pembayaran" di lajur "Keuangan".
