Kantor Penanaman Modal dan Pelayanan Terpadu Satu Pintu (DPMPTSP) Kabupaten Sleman memproses permohonan izin bangunan melalui Permit Portal. Buatlah diagram sekuens UML dari satu izin, mulai dari pengajuan hingga penerbitan, dengan pesan ditampilkan secara berurutan.

Partisipannya adalah aktor "Pemohon", "Verifikator teknis", dan "Pemeriksa lapangan", serta lifeline "Permit Portal", "Document Management System", "Bank Pembangunan Daerah", "E-Signature Service", dan "OSS System".

Pesan berjalan dengan urutan berikut. (1) "Pemohon" mengirim "Ajukan permohonan" ke "Permit Portal". (2) Portal mengirim "Simpan dokumen" ke "Document Management System", yang mengembalikan "ID dokumen" (3). (4) Portal mengirim "Beri tahu tugas verifikasi" secara asinkron ke "Verifikator teknis", yang membalas dengan "Catat hasil verifikasi" (5). (6) Portal mengirim "Tugaskan pemeriksaan" secara asinkron ke "Pemeriksa lapangan", yang mengirim "Unggah laporan pemeriksaan" (7) kembali ke portal. (8) Portal mengirim "Kirim tagihan pembayaran" secara asinkron ke Pemohon, yang mengirim "Bayar retribusi" (9) ke "Bank Pembangunan Daerah". Bank mengirim "Konfirmasi pembayaran" (10) secara asinkron ke portal.

Portal kemudian mengirim "Minta tanda tangan" (11) ke "E-Signature Service", yang membalas "Izin yang ditandatangani" (12). Portal mengirim "Arsipkan izin" (13) ke Document Management System dan "Perbarui status izin" (14) ke "OSS System". Terakhir, portal mengirim "Beri tahu izin terbit" (15) secara asinkron ke Pemohon.

Fragmen perulangan "[sampai dokumen lengkap]" membingkai pertukaran dokumen, dan fragmen alternatif "[pembayaran dikonfirmasi]" membingkai pertukaran pembayaran.
