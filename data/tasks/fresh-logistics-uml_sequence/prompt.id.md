PT Samudra Nusantara Logistik adalah perusahaan freight forwarding fiktif yang berpusat di Surabaya, di sebelah Pelabuhan Tanjung Perak. Perusahaan ini memindahkan kargo antarpulau di Indonesia dan menjalankan truknya sendiri untuk penjemputan dan pengantaran.

Buatlah diagram urutan UML tentang satu kiriman dari permintaan pengirim sampai pembayaran. Garis hidupnya adalah "Pengirim", "Layanan Pelanggan", "Petugas Gudang", "Dispatcher", "Sopir", "Agen Pelabuhan", "Penerima", "Petugas Keuangan", "Sistem Manajemen Transportasi", "Sistem Manajemen Gudang", "Aplikasi Mobile Sopir", "Message Broker", "Portal Pelacakan Pelanggan", "Sistem Bea Cukai INSW", "Perusahaan Pelayaran" dan "Bank Pembayaran". Pesan diberi nomor 1 sampai 41 sesuai urutan pengirimannya.

1. Panggilan sinkron dari "Pengirim" ke "Layanan Pelanggan", berlabel "Minta pemesanan".
2. Panggilan sinkron dari "Layanan Pelanggan" ke "Sistem Manajemen Transportasi", berlabel "Buat kiriman".
3. Balasan dari "Sistem Manajemen Transportasi" ke "Layanan Pelanggan", berlabel "Nomor kiriman".
4. Pesan asinkron dari "Layanan Pelanggan" ke "Pengirim", berlabel "Kirim penawaran".
5. Pesan asinkron dari "Pengirim" ke "Layanan Pelanggan", berlabel "Terima penawaran".
6. Panggilan sinkron dari "Dispatcher" ke "Sistem Manajemen Transportasi", berlabel "Tugaskan sopir dan kendaraan".
7. Pesan asinkron dari "Sistem Manajemen Transportasi" ke "Message Broker", berlabel "Terbitkan tugas penjemputan".
8. Pesan asinkron dari "Message Broker" ke "Aplikasi Mobile Sopir", berlabel "Dorong tugas penjemputan".
9. Panggilan sinkron dari "Sopir" ke "Aplikasi Mobile Sopir", berlabel "Konfirmasi penjemputan".
10. Pesan asinkron dari "Aplikasi Mobile Sopir" ke "Message Broker", berlabel "Terbitkan peristiwa pelacakan".
11. Pesan asinkron dari "Message Broker" ke "Portal Pelacakan Pelanggan", berlabel "Perbarui pelacakan".
12. Panggilan sinkron dari "Pengirim" ke "Portal Pelacakan Pelanggan", berlabel "Periksa status".
13. Balasan dari "Portal Pelacakan Pelanggan" ke "Pengirim", berlabel "Peristiwa pelacakan".
14. Panggilan sinkron dari "Sopir" ke "Petugas Gudang", berlabel "Serahkan kargo".
15. Panggilan sinkron dari "Petugas Gudang" ke "Sistem Manajemen Gudang", berlabel "Pindai dan timbang paket".
16. Balasan dari "Sistem Manajemen Gudang" ke "Petugas Gudang", berlabel "Paket tercatat".

Bingkai alternatif berlabel "rusak / utuh" ditampilkan sebagai bingkai tersendiri, tidak digambar mengelilingi pesan mana pun. Pesannya berurutan:

17. Panggilan sinkron dari "Petugas Gudang" ke "Sistem Manajemen Gudang", berlabel "Catat kerusakan".
18. Pesan asinkron dari "Sistem Manajemen Gudang" ke "Layanan Pelanggan", berlabel "Beri tahu kerusakan".
19. Pesan asinkron dari "Layanan Pelanggan" ke "Pengirim", berlabel "Laporkan kerusakan".

20. Pesan asinkron dari "Sistem Manajemen Gudang" ke "Message Broker", berlabel "Terbitkan peristiwa diterima". Bingkai perulangan berlabel "untuk setiap paket" ditampilkan sebagai bingkai tersendiri di samping pesan ini.
21. Panggilan sinkron dari "Petugas Gudang" ke "Sistem Manajemen Gudang", berlabel "Buat manifes".
22. Pesan asinkron dari "Sistem Manajemen Gudang" ke "Sistem Manajemen Transportasi", berlabel "Kirim manifes".
23. Panggilan sinkron dari "Agen Pelabuhan" ke "Perusahaan Pelayaran", berlabel "Pesan ruang kapal".
24. Balasan dari "Perusahaan Pelayaran" ke "Agen Pelabuhan", berlabel "Konfirmasi pemesanan".

Bingkai alternatif berlabel "lolos / ditanyakan" ditampilkan sebagai bingkai tersendiri, tidak digambar mengelilingi pesan mana pun. Pesannya berurutan:

25. Panggilan sinkron dari "Agen Pelabuhan" ke "Sistem Bea Cukai INSW", berlabel "Ajukan pemberitahuan pabean".
26. Balasan dari "Sistem Bea Cukai INSW" ke "Agen Pelabuhan", berlabel "Persetujuan pelepasan".
27. Panggilan sinkron dari "Agen Pelabuhan" ke "Sistem Bea Cukai INSW", berlabel "Jawab pertanyaan", dipakai ketika bea cukai mempertanyakan pemberitahuan.

28. Pesan asinkron dari "Agen Pelabuhan" ke "Sistem Manajemen Transportasi", berlabel "Perbarui status pelepasan".
29. Pesan asinkron dari "Sistem Manajemen Transportasi" ke "Message Broker", berlabel "Terbitkan peristiwa pelepasan".
30. Panggilan sinkron dari "Dispatcher" ke "Sistem Manajemen Transportasi", berlabel "Rencanakan rute pengiriman".
31. Pesan asinkron dari "Sistem Manajemen Transportasi" ke "Aplikasi Mobile Sopir", berlabel "Kirim tugas pengiriman".
32. Panggilan sinkron dari "Sopir" ke "Penerima", berlabel "Antar kargo".
33. Balasan dari "Penerima" ke "Sopir", berlabel "Tanda terima".

Bingkai alternatif berlabel "penerima hadir / tidak ada" ditampilkan sebagai bingkai tersendiri, tidak digambar mengelilingi pesan mana pun. Pesannya berurutan:

34. Panggilan sinkron dari "Sopir" ke "Aplikasi Mobile Sopir", berlabel "Rekam bukti pengiriman".
35. Pesan asinkron dari "Aplikasi Mobile Sopir" ke "Sistem Manajemen Transportasi", berlabel "Unggah bukti pengiriman".
36. Pesan asinkron dari "Sopir" ke "Dispatcher", berlabel "Laporkan pengiriman gagal", dipakai ketika penerima tidak ada.

37. Panggilan sinkron dari "Petugas Keuangan" ke "Sistem Manajemen Transportasi", berlabel "Terbitkan faktur".
38. Pesan asinkron dari "Petugas Keuangan" ke "Pengirim", berlabel "Kirim faktur".

Bingkai opsional berlabel "pembayaran jatuh tempo" ditampilkan sebagai bingkai tersendiri, tidak digambar mengelilingi pesan mana pun. Pesannya berurutan:

39. Pesan asinkron dari "Petugas Keuangan" ke "Pengirim", berlabel "Kirim pengingat".

40. Panggilan sinkron dari "Pengirim" ke "Bank Pembayaran", berlabel "Transfer pembayaran".
41. Pesan asinkron dari "Bank Pembayaran" ke "Sistem Manajemen Transportasi", berlabel "Konfirmasi pembayaran".
