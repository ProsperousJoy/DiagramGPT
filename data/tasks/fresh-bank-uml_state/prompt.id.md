Bank Pesisir Nusantara adalah bank pembangunan daerah fiktif yang dimiliki pemerintah provinsi. Kredit usaha kecil dilunasi dengan angsuran bulanan. Permohonan dapat dibatalkan oleh nasabah ketika masih berupa draf atau ketika penawaran kedaluwarsa, dan kredit yang menunggak angsurannya menjadi menunggak sampai tunggakannya dilunasi.

Buatlah diagram mesin status UML tentang siklus hidup permohonan kredit usaha kecil, dari draf sampai kredit yang ditutup.

Diagram dimulai dari status awal tanpa label yang mengarah ke status "Draf". Dari "Draf", transisi berlabel "ajukan [dokumen lengkap] / daftarkan di LOS" menuju status "Diajukan". Transisi kedua dari "Draf" berlabel "tarik kembali" menuju status "Dibatalkan".

Dari "Diajukan", transisi berlabel "mulai tinjau" menuju status komposit "Sedang Ditinjau". Status komposit ini memiliki substatus sendiri dan status awal sendiri. Status awal dari "Sedang Ditinjau" mengarah ke substatus "Pemeriksaan KYC". Transisi berlabel "e-KTP terverifikasi / minta laporan SLIK" berjalan dari "Pemeriksaan KYC" ke substatus "Pemeriksaan SLIK". Transisi berlabel "SLIK dapat diterima" berjalan dari "Pemeriksaan SLIK" ke substatus "Survei Agunan". Transisi berlabel "agunan memadai / hitung skor kredit" berjalan dari "Survei Agunan" ke substatus "Analisis Kredit". Semua substatus tersebut berada di dalam "Sedang Ditinjau", dan status komposit itu tidak memiliki substatus lain.

Dua transisi keluar dari status komposit "Sedang Ditinjau". Transisi berlabel "pemeriksaan gagal / beri tahu nasabah" menuju "Ditolak". Transisi berlabel "analisis selesai / kirim rekomendasi" menuju status "Menunggu Persetujuan".

Dari "Menunggu Persetujuan", transisi berlabel "keputusan dibuat" menuju pseudostate pilihan "Keputusan". Dari "Keputusan", transisi berlabel "[disetujui] / beri tahu nasabah" menuju "Disetujui", dan transisi berlabel "[ditolak] / beri tahu nasabah" menuju "Ditolak".

Dari "Disetujui", transisi berlabel "nasabah menandatangani / ikat agunan" menuju "Perjanjian Ditandatangani". Transisi kedua dari "Disetujui" berlabel "penawaran kedaluwarsa" menuju "Dibatalkan".

Dari "Perjanjian Ditandatangani", transisi berlabel "cairkan / buat jadwal angsuran" menuju status komposit "Kredit Aktif". "Kredit Aktif" memiliki status awal sendiri yang mengarah ke substatus "Lancar". Dari "Lancar", transisi berlabel "angsuran terlewat [jatuh tempo lewat]" menuju substatus "Menunggak". Dari "Menunggak", transisi berlabel "bayar angsuran [tunggakan lunas]" kembali ke "Lancar". Baik "Lancar" maupun "Menunggak" berada di dalam "Kredit Aktif".

Transisi berlabel "angsuran terakhir lunas" keluar dari status komposit "Kredit Aktif" dan menuju status "Lunas". Dari "Lunas", transisi tanpa label menuju status akhir.

"Ditolak" dan "Dibatalkan" masing-masing memiliki transisi tanpa label yang menuju status akhir kedua, yang dipakai bersama. Jadi diagram memiliki dua status akhir: satu dicapai dari "Lunas", dan satu lagi dicapai dari "Ditolak" dan "Dibatalkan".
