Bank Pesisir Nusantara adalah bank pembangunan daerah fiktif yang dimiliki pemerintah provinsi. Kantor cabang utamanya memberikan kredit usaha kecil, seperti Kredit Usaha Rakyat (KUR), dan kredit mikro kepada pedagang, nelayan dan pemilik bengkel. Bank menyimpan data nasabah, rekening tabungan, permohonan kredit, agunan, skor kredit, perjanjian kredit, jadwal angsuran, angsuran, polis asuransi dan keputusan persetujuan.

Buatlah diagram kelas UML tentang informasi yang disimpan untuk kredit usaha kecil dan kelas-kelas yang bekerja dengannya, termasuk layanan eksternal yang dipanggil bank.

Kelas abstrak "Nasabah" adalah konsep umum tentang nasabah bank. Dua kelas memperluasnya: "Nasabah Perorangan" dan "Pemilik Usaha Mikro" keduanya adalah jenis dari "Nasabah", ditunjukkan dengan panah generalisasi yang mengarah ke atas, ke "Nasabah".

"Nasabah" memiliki asosiasi berlabel "memiliki" dengan "Rekening Tabungan". "Nasabah" juga memiliki asosiasi berlabel "mengajukan" dengan "Permohonan Kredit".

"Permohonan Kredit" adalah kelas utama. Kelas ini tersusun dari "Skor Kredit": permohonan kredit memiliki skor kredit, dan jika permohonan dihapus, skor kredit ikut terhapus. "Permohonan Kredit" mengagregasi "Agunan", artinya agunan merupakan bagian dari permohonan tetapi dapat ada secara terpisah. "Permohonan Kredit" memiliki asosiasi berlabel "berstatus" dengan enumerasi "Status Kredit". Ia juga memiliki asosiasi berlabel "mengarah ke" dengan "Perjanjian Kredit".

"Keputusan Persetujuan" memiliki asosiasi berlabel "memutuskan" dengan "Permohonan Kredit". "Komite Kredit" memiliki asosiasi berlabel "menerbitkan" dengan "Keputusan Persetujuan".

"Perjanjian Kredit" tersusun dari "Jadwal Angsuran", yang selanjutnya tersusun dari "Angsuran". Jadi jadwal angsuran dan angsurannya hanya ada sebagai bagian dari perjanjian kredit. "Perjanjian Kredit" memiliki asosiasi berlabel "ditanggung oleh" dengan "Polis Asuransi". Ia juga memiliki asosiasi berlabel "dicairkan oleh" dengan "Pencairan", dan "Pencairan" memiliki asosiasi berlabel "dikreditkan kepada" dengan "Rekening Tabungan".

Kelas abstrak "Pegawai Bank" digeneralisasi oleh empat kelas: "Layanan Nasabah", "Account Officer", "Analis Kredit" dan "Kepala Cabang". Masing-masing adalah jenis pegawai bank, dengan panah generalisasi yang mengarah dari kelas khusus ke "Pegawai Bank". "Cabang" mengagregasi "Pegawai Bank", sehingga cabang adalah keseluruhan yang mengelompokkan pegawainya tanpa memilikinya. "Komite Kredit" mengagregasi "Kepala Cabang".

Setiap peran berhubungan dengan permohonan kredit dengan caranya sendiri. "Account Officer" memiliki asosiasi berlabel "mensurvei" dengan "Permohonan Kredit". "Analis Kredit" memiliki asosiasi berlabel "menganalisis" dengan "Permohonan Kredit".

Layanan eksternal berada di sisi kanan. "Adapter SLIK" mewujudkan antarmuka "Layanan Biro Kredit", dan "Adapter Dukcapil" mewujudkan antarmuka "Layanan Verifikasi Identitas". "Layanan Nasabah" memiliki ketergantungan berlabel "menggunakan" terhadap "Layanan Verifikasi Identitas", dan "Analis Kredit" memiliki ketergantungan berlabel "menanyakan" terhadap "Layanan Biro Kredit".
