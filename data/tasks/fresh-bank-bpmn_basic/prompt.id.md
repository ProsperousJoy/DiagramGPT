Bank Pesisir Nusantara adalah bank pembangunan daerah fiktif yang dimiliki pemerintah provinsi. Kantor cabang utamanya di Cabang Utama memberikan kredit usaha kecil, seperti Kredit Usaha Rakyat (KUR), kepada pedagang, nelayan dan pemilik bengkel. Setiap permohonan diperiksa dokumennya, identitasnya, riwayat kreditnya dan agunannya sebelum bank memutuskan.

Buatlah diagram proses BPMN tentang cara kantor cabang menangani permohonan kredit usaha kecil dari penerimaan sampai pencairan.

Proses dimulai dengan event awal bernama "Permohonan diterima". Alirannya menuju tugas "Daftarkan permohonan". Dari situ aliran sampai pada titik penggabungan tanpa label, tempat proses dilanjutkan ke tugas "Periksa kelengkapan dokumen". Tugas ini mengarah ke keputusan "Lengkap?". Jika jawabannya "tidak", aliran menuju tugas "Minta dokumen yang kurang", lalu kembali ke titik penggabungan yang sama agar dokumen diperiksa lagi. Jika jawabannya "ya", aliran menuju tugas "Verifikasi e-KTP di Dukcapil".

Setelah pemeriksaan itu, keputusan "e-KTP valid?" berlaku. Jika jawabannya "ya", aliran dilanjutkan ke tugas "Periksa SLIK di OJK". Kemudian keputusan "SLIK dapat diterima?" berlaku; jika "ya", aliran menuju tugas "Survei agunan", lalu ke keputusan "Agunan memadai?". Jika "ya", aliran menuju tugas "Hitung skor kredit", yang diikuti tugas "Analisis Kredit".

Setelah analisis, diambil keputusan "Jumlah di atas Rp 50 juta?". Jika "ya", aliran menuju tugas "Persetujuan komite kredit". Jika "tidak", aliran menuju tugas "Persetujuan kepala cabang". Kedua tugas persetujuan itu mengalir ke titik penggabungan kedua yang tanpa label, lalu menuju keputusan "Disetujui?".

Jika "Disetujui?" bernilai "ya", aliran menuju tugas "Tandatangani perjanjian kredit", lalu tugas "Daftarkan asuransi jiwa kredit", lalu tugas "Cairkan kredit", lalu tugas "Buat jadwal angsuran", dan proses berakhir dengan event akhir bernama "Kredit dicairkan".

Sisi penolakan bekerja sebagai berikut. Jawaban "tidak" pada "e-KTP valid?", jawaban "tidak" pada "SLIK dapat diterima?", jawaban "tidak" pada "Agunan memadai?", dan jawaban "tidak" pada "Disetujui?" semuanya menuju titik penggabungan ketiga yang tanpa label. Dari sana aliran menuju tugas "Beri tahu penolakan", lalu ke event akhir "Permohonan ditolak".

Tidak ada tugas atau keputusan yang berada di dalam lajur atau kolam: semuanya diletakkan langsung di dalam satu proses. Setiap aliran hanya memiliki satu arah, dari elemen tempat aliran itu mulai ke elemen tempat aliran itu berakhir.
