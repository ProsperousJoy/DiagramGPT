Universitas Cahaya Nusantara (UCN) di Semarang menerima pendaftaran dari lulusan sekolah menengah melalui kantor PMB. Proses penerimaan melibatkan universitas, calon mahasiswa, dan sebuah bank mitra. Buatlah diagram kolaborasi BPMN tentang proses penerimaan dengan tiga pool.

Pool "Calon mahasiswa" berisi start event "Memutuskan mendaftar", dilanjutkan dengan tugas "Kirim pendaftaran", tugas "Bayar biaya pendaftaran", dan receive task "Terima hasil". Proses berakhir pada end event "Hasil diterima".

Pool "Universitas" memiliki tiga lane: "Staf PMB", "Petugas keuangan", dan "Dosen penilai". Di lane "Staf PMB", message start event "Pendaftaran diterima" memulai tugas "Verifikasi dokumen", yang menuju parallel gateway dan memecah alur. Satu cabang menuju "Konfirmasi pembayaran" di lane "Petugas keuangan", dan cabang lainnya menuju "Nilai calon mahasiswa" di lane "Dosen penilai". Kedua cabang bergabung kembali di parallel gateway kedua pada lane Staf PMB, lalu tugas "Umumkan hasil" diikuti end event "Penerimaan ditutup". Boundary event "Batas waktu pembayaran" terpasang pada "Konfirmasi pembayaran" dan menuju end event "Pendaftaran kedaluwarsa" di lane Petugas keuangan.

Pool "Bank" berisi message start event "Transfer diterima", dilanjutkan dengan service task "Catat pembayaran" dan message end event "Pembayaran diberitahukan".

Empat message flow melintasi pool. "Kirim pendaftaran" mengirim pesan berlabel "pendaftaran" ke "Pendaftaran diterima". "Bayar biaya pendaftaran" mengirim pesan berlabel "transfer" ke "Transfer diterima". "Pembayaran diberitahukan" mengirim pesan berlabel "notifikasi pembayaran" ke "Konfirmasi pembayaran". Terakhir, "Umumkan hasil" mengirim pesan berlabel "hasil" ke "Terima hasil".
