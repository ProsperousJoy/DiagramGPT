PT Samudra Nusantara Logistik adalah perusahaan freight forwarding fiktif dengan pusat utamanya di Surabaya, di sebelah Pelabuhan Tanjung Perak. Perusahaan ini memindahkan kargo antarpulau di Indonesia, sebagian besar lewat laut dalam kontainer, dan menjalankan truknya sendiri untuk penjemputan dan pengantaran. Setiap kiriman melewati serangkaian status di sistem perusahaan, dari penawaran sampai kiriman ditutup.

Buatlah diagram mesin status UML tentang siklus hidup sebuah kiriman, dari penawaran pertama sampai kiriman ditutup, yang menampilkan status dan transisi di antara status-status tersebut.

Diagram dimulai dari status awal tanpa label yang mengarah ke status "Ditawarkan". Dari "Ditawarkan", transisi berlabel "terima penawaran [penawaran berlaku] / buat kiriman" menuju status "Dipesan". Transisi kedua dari "Ditawarkan", berlabel "penawaran kedaluwarsa", menuju "Dibatalkan".

Dari "Dipesan", transisi berlabel "tugaskan sopir / beri tahu pengirim" menuju status "Penjemputan Dijadwalkan". Transisi kedua dari "Dipesan", berlabel "batalkan pemesanan / beri tahu pelanggan", menuju "Dibatalkan".

Dari "Penjemputan Dijadwalkan", transisi berlabel "sopir mengonfirmasi penjemputan / mulai pelacakan" menuju status "Dijemput". Dari "Dijemput", transisi berlabel "pindai di gudang / timbang paket" menuju status "Di Gudang Asal".

Dari "Di Gudang Asal", transisi berlabel "kerusakan ditemukan / catat laporan kerusakan" menuju status "Rusak". Transisi berlabel "klaim diselesaikan" kembali dari "Rusak" ke "Di Gudang Asal". Transisi kedua dari "Di Gudang Asal", berlabel "manifes ditutup [dokumen lengkap] / serahkan ke pengangkut", menuju status komposit "Dalam Perjalanan".

Status komposit "Dalam Perjalanan" memiliki status awal sendiri yang mengarah ke substatus "Pelepasan Bea Cukai". Transisi berlabel "bea cukai lolos" berjalan dari "Pelepasan Bea Cukai" ke substatus "Dimuat di Kapal". Transisi berlabel "kapal berangkat" berjalan dari "Dimuat di Kapal" ke substatus "Berlayar". Transisi berlabel "kapal tiba / bongkar kargo" berjalan dari "Berlayar" ke substatus "Di Pelabuhan Tujuan". Keempat substatus itu berada di dalam "Dalam Perjalanan". Di dalam "Dalam Perjalanan" juga terdapat pseudostate riwayat tanpa label, yang mengingat substatus terakhir tempat kiriman berada.

Status komposit "Dalam Perjalanan" memiliki transisi berlabel "keterlambatan dilaporkan / beri tahu penerima" yang keluar darinya dan menuju status "Tertunda". Dari "Tertunda", transisi berlabel "keterlambatan teratasi" menuju pseudostate riwayat tanpa label di dalam "Dalam Perjalanan", sehingga kiriman kembali ke substatus tempat ia berada sebelum terlambat.

Dari "Di Pelabuhan Tujuan", transisi berlabel "pelepasan pelabuhan / kirim tugas pengiriman" menuju status "Dalam Pengantaran". Dari "Dalam Pengantaran", transisi berlabel "upaya pengiriman" menuju pseudostate pilihan tanpa label. Dari pilihan itu, transisi berlabel "[penerima menandatangani] / rekam bukti pengiriman" menuju "Terkirim", dan transisi berlabel "[penerima tidak ada]" menuju "Pengiriman Gagal". Dari "Pengiriman Gagal", transisi berlabel "jadwalkan ulang / kirim tugas pengiriman baru" kembali ke "Dalam Pengantaran".

Dari "Terkirim", transisi berlabel "pengiriman dikonfirmasi / terbitkan faktur" menuju status "Ditagih". Dari "Ditagih", transisi berlabel "pembayaran diterima / tutup kiriman" menuju status akhir tanpa label. Dari "Dibatalkan", transisi berlabel "pemesanan ditutup" juga menuju status akhir yang sama, sehingga status akhir itu dipakai bersama oleh kedua jalur.
