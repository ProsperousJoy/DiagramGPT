Di Universitas Cahaya Nusantara (UCN), permohonan untuk belajar berpindah melalui serangkaian status, dari draf hingga hasil akhir. Buatlah diagram mesin status UML tentang siklus hidup sebuah pendaftaran.

Pendaftaran dimulai dari initial state dan berpindah ke "Draf" melalui "daftar". Dari "Draf", calon mahasiswa melakukan transisi "kirim formulir" ke "Diajukan". Dari "Diajukan", transisi "verifikasi dokumen [dokumen valid]" menuju "Menunggu pembayaran". Transisi kedua dari "Diajukan" kembali ke "Draf" berlabel "minta perbaikan [dokumen belum lengkap]".

Dari "Menunggu pembayaran", transisi "pembayaran diterima / terbitkan kuitansi" menuju "Dibayar", dan transisi "batas waktu terlewati" menuju "Kedaluwarsa". "Dibayar" berpindah ke "Sedang dinilai" melalui "penilaian selesai". Dari "Sedang dinilai", "umumkan hasil" menuju pseudostate pilihan. Pilihan ini mengirim pendaftaran ke "Diterima" jika guard "[nilai lulus]" terpenuhi, dan ke "Ditolak" jika "[nilai tidak lulus]" terpenuhi.

"Diterima" berpindah ke "Terdaftar" melalui "daftar ulang / terbitkan NIM", dan juga dapat berpindah ke "Kedaluwarsa" melalui "batas waktu terlewati". "Terdaftar", "Ditolak", dan "Kedaluwarsa" masing-masing memiliki transisi tanpa label menuju final state.
