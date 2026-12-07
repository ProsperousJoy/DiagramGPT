PT Samudra Nusantara Logistik adalah perusahaan freight forwarding fiktif dengan pusat utamanya di Surabaya, di sebelah Pelabuhan Tanjung Perak. Perusahaan ini memindahkan kargo antarpulau di Indonesia, sebagian besar lewat laut dalam kontainer, sedangkan kargo mendesak diberangkatkan lewat udara dari Bandara Juanda. Perusahaan menjalankan truknya sendiri untuk penjemputan dan pengantaran.

Buatlah diagram proses BPMN tentang cara perusahaan menangani pemesanan, mulai dari saat permintaan pemesanan diterima sampai kiriman ditutup.

Proses dimulai dengan event awal "Permintaan pemesanan diterima". Aliran menuju tugas "Catat pemesanan", lalu tugas "Siapkan penawaran", lalu keputusan "Penawaran diterima?". Jika jawabannya "tidak", aliran langsung menuju event akhir "Pemesanan dibatalkan". Jika jawabannya "ya", aliran menuju tugas "Jadwalkan penjemputan", lalu tugas "Jemput kargo", lalu tugas "Timbang dan terima kargo".

Setelah penimbangan, diambil keputusan "Kargo rusak?". Jika "ya", aliran menuju tugas "Catat laporan kerusakan", lalu ke tugas "Beri tahu pengirim". Jika "tidak", aliran langsung menuju titik penggabungan tanpa label. Aliran dari "Beri tahu pengirim" juga masuk ke titik penggabungan itu, sehingga kedua jalur bertemu di sana. Dari titik penggabungan aliran menuju tugas "Gabungkan paket", lalu tugas "Buat manifes".

Setelah manifes, diambil keputusan "Udara atau laut?". Jika "udara", aliran menuju tugas "Pesan kargo udara". Jika "laut", aliran menuju tugas "Pesan kontainer laut". Kedua tugas pemesanan itu mengalir ke titik penggabungan tanpa label, yang dilanjutkan ke titik penggabungan kedua tanpa label, lalu ke tugas "Ajukan pemberitahuan pabean".

Setelah pemberitahuan pabean, diambil keputusan "Bea cukai lolos?". Jika "ya", aliran menuju tugas "Angkut ke hub tujuan". Jika "tidak", aliran menuju tugas "Jawab pertanyaan bea cukai", lalu kembali ke titik penggabungan kedua tanpa label, sehingga pemberitahuan diproses ulang setelah pertanyaan dijawab. Aliran dari "Angkut ke hub tujuan" masuk ke titik penggabungan ketiga tanpa label, yang menuju tugas "Antar ke penerima".

Setelah pengantaran, diambil keputusan "Terkirim?". Jika "ya", aliran menuju tugas "Rekam bukti pengiriman", lalu tugas "Terbitkan faktur", lalu tugas "Terima pembayaran", dan proses berakhir pada event akhir "Kiriman ditutup". Jika "tidak", aliran menuju tugas "Jadwalkan ulang pengiriman", lalu kembali ke titik penggabungan ketiga tanpa label, sehingga pengiriman dicoba lagi.

Semua tugas, keputusan dan event diletakkan langsung di dalam satu proses, tanpa lajur atau kolam, dan setiap aliran hanya memiliki satu arah dari elemen tempat aliran itu mulai ke elemen tempat aliran itu berakhir.
