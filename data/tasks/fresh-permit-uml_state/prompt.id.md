Di kantor DPMPTSP Kabupaten Sleman, permohonan izin bangunan berpindah melalui serangkaian status dari draf hingga hasil akhir. Buatlah diagram mesin status UML tentang siklus hidup sebuah permohonan izin.

Pendaftaran dimulai dari initial state dan berpindah ke "Draf" tanpa label. Dari "Draf", "ajukan" menuju "Diajukan", dan "tugaskan petugas" menuju "Pemeriksaan dokumen". Dari "Pemeriksaan dokumen", transisi "pemeriksaan selesai [dokumen belum lengkap] / beri tahu pemohon" menuju "Revisi diminta", sedangkan "pemeriksaan selesai [dokumen lengkap]" menuju "Verifikasi teknis".

"Revisi diminta" memiliki dua transisi keluar. "ajukan ulang" mengembalikan permohonan ke "Pemeriksaan dokumen". "30 hari terlewati / kirim surat penolakan" menuju "Ditolak".

Dari "Verifikasi teknis", "verifikasi selesai" menuju pseudostate pilihan. Guard "[memenuhi] / terbitkan tagihan pembayaran" menuju "Menunggu pembayaran", dan guard "[tidak memenuhi] / kirim surat penolakan" menuju "Ditolak". "Menunggu pembayaran" berpindah ke "Menunggu tanda tangan" melalui "pembayaran dikonfirmasi". "Menunggu tanda tangan" berpindah ke "Izin terbit" melalui "tanda tangani / terbitkan izin". "Izin terbit" dan "Ditolak" masing-masing memiliki transisi tanpa label ke final state.
