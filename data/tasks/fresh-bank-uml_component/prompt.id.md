Bank Pesisir Nusantara adalah bank pembangunan daerah fiktif yang dimiliki pemerintah provinsi. Kredit usaha kecil ditangani oleh sejumlah aplikasi dan konektor. Sistem pengajuan kredit menangani pendaftaran, hasil survei, penilaian, persetujuan dan perjanjian, sedangkan sistem inti perbankan menyimpan rekening tabungan, pencairan dan pencatatan angsuran. Nasabah menggunakan aplikasi mobile, dan ESB / API Gateway menghubungkan aplikasi mobile, sistem pengajuan kredit dan sistem inti.

Buatlah diagram komponen UML tentang komponen perangkat lunak bank ini dan cara komponen-komponen itu dihubungkan melalui antarmuka yang disediakan dan yang dibutuhkan.

Komponennya adalah "Aplikasi Mobile Banking", "ESB API Gateway", "Sistem Pengajuan Kredit", "Sistem Inti Perbankan", "Konektor SLIK", "Konektor Dukcapil", "Modul Penilaian Kredit", "Layanan Notifikasi", "Aplikasi Teller" dan "Konektor Asuransi". Setiap komponen menyediakan dan membutuhkan antarmuka, yang ditampilkan sebagai simpul antarmuka tersendiri. Antarmuka yang disediakan adalah tawaran dari komponen, sedangkan antarmuka yang dibutuhkan adalah kebutuhan komponen. Konektor rakitan menghubungkan antarmuka yang dibutuhkan ke antarmuka yang disediakan.

"ESB API Gateway" menyediakan antarmuka "API Mobile". "Aplikasi Mobile Banking" membutuhkan "API Mobile", dan memiliki konektor rakitan ke "ESB API Gateway", sehingga aplikasi menggunakan API gateway tersebut. "ESB API Gateway" membutuhkan antarmuka "API Permohonan Kredit", yang disediakan oleh "Sistem Pengajuan Kredit". "ESB API Gateway" juga memiliki konektor rakitan ke "Sistem Pengajuan Kredit".

"Sistem Pengajuan Kredit" menyediakan "API Permohonan Kredit" dan membutuhkan "API Rekening". "Sistem Inti Perbankan" menyediakan "API Rekening", sehingga "Sistem Pengajuan Kredit" terhubung ke "Sistem Inti Perbankan" melalui konektor rakitan.

"Sistem Pengajuan Kredit" membutuhkan tiga antarmuka dari komponen khusus. Ia membutuhkan "Kueri Riwayat Kredit", yang disediakan oleh "Konektor SLIK", dan "Pemeriksaan Identitas", yang disediakan oleh "Konektor Dukcapil". Ia juga membutuhkan "API Penilaian", yang disediakan oleh "Modul Penilaian Kredit". Setiap komponen ini terhubung ke "Sistem Pengajuan Kredit" melalui konektor rakitan.

"Sistem Pengajuan Kredit" juga membutuhkan "API Notifikasi", yang disediakan oleh "Layanan Notifikasi", dan membutuhkan "API Polis", yang disediakan oleh "Konektor Asuransi". Kedua komponen ini terhubung ke "Sistem Pengajuan Kredit" melalui konektor rakitan.

"Aplikasi Teller" membutuhkan "Pencatatan Pembayaran", yang disediakan oleh "Sistem Inti Perbankan". Ia memiliki konektor rakitan ke "Sistem Inti Perbankan". Sebaliknya, "Sistem Inti Perbankan" membutuhkan "Peringatan Pembayaran", yang disediakan oleh "Layanan Notifikasi", dan memiliki konektor rakitan ke "Layanan Notifikasi".

Ringkasnya, "Sistem Pengajuan Kredit" adalah komponen pusat. Ia terhubung ke "ESB API Gateway" melalui "API Permohonan Kredit" yang dibutuhkan, dan ke "Sistem Inti Perbankan" melalui "API Rekening". Ia juga terhubung ke "Konektor SLIK", "Konektor Dukcapil", "Modul Penilaian Kredit", "Layanan Notifikasi" dan "Konektor Asuransi" melalui antarmuka yang diuraikan di atas.
