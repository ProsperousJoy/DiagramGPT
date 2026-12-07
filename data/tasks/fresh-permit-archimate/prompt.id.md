Kantor Penanaman Modal dan Pelayanan Terpadu Satu Pintu (DPMPTSP) Kabupaten Sleman menerbitkan persetujuan bangunan gedung (PBG) untuk toko, kantor, dan gudang. Buatlah ArchiMate layered view dari layanan perizinan, yang menampilkan lapisan bisnis, aplikasi, dan teknologi.

Pada lapisan bisnis, aktor "Pemohon" dilayani oleh layanan bisnis "Layanan izin bangunan", yang direalisasikan oleh proses bisnis "Proses permohonan izin". Proses tersebut ditugaskan kepada tiga peran bisnis: "Petugas loket", "Verifikator teknis", dan "Kepala kantor". Proses itu mengakses objek bisnis "Permohonan izin" dan "Izin", dan dilayani oleh layanan pemrosesan permohonan. "Permohonan izin" direalisasikan oleh objek data "Rekam permohonan".

Pada lapisan aplikasi, komponen aplikasi "Permit Portal" merealisasikan layanan aplikasi "Layanan pemrosesan permohonan" dan tersusun dari antarmuka aplikasi "Formulir permohonan daring", yang melayani "Pemohon". "Document Management System" dan "E-Signature Service" keduanya melayani Permit Portal. Permit Portal mengakses objek data "Rekam permohonan".

Pada lapisan teknologi, node "Pusat data pemerintah" tersusun dari perangkat lunak sistem "Server aplikasi" dan "Server basis data". Server basis data merealisasikan layanan teknologi "Layanan basis data", yang melayani Permit Portal, dan Server aplikasi juga melayani Permit Portal.
