PT Samudra Nusantara Logistik adalah perusahaan freight forwarding fiktif dengan pusat utamanya di Surabaya, di sebelah Pelabuhan Tanjung Perak. Perangkat lunaknya dibangun di sekitar Sistem Manajemen Transportasi (TMS), yang mengelola kiriman, manifes, rute dan kendaraan, serta Sistem Manajemen Gudang. Di sekitar TMS terdapat layanan kecil untuk API, pelacakan, penagihan, notifikasi, bea cukai dan pembayaran, dan sebuah message broker meneruskan peristiwa di antara mereka.

Buatlah diagram komponen UML tentang komponen perangkat lunak perusahaan dan cara komponen-komponen itu dihubungkan melalui antarmuka yang disediakan dan yang dibutuhkan.

Komponennya adalah "Portal Pelacakan Pelanggan", "API Gateway", "Sistem Manajemen Transportasi", "Sistem Manajemen Gudang", "Aplikasi Mobile Sopir", "Message Broker", "Layanan Penagihan", "Layanan Notifikasi", "Gerbang Bea Cukai", "Adapter Pembayaran", "Integrasi Kurir" dan "Layanan Pelacakan". Setiap antarmuka ditampilkan sebagai antarmuka yang disediakan terpisah, yang ditawarkan oleh komponen, dan antarmuka yang dibutuhkan terpisah, yang dibutuhkan oleh komponen. Konektor rakitan berjalan dari komponen yang membutuhkan antarmuka ke komponen yang menyediakannya.

"Layanan Pelacakan" menyediakan antarmuka "API Pelacakan", yang dibutuhkan oleh "Portal Pelacakan Pelanggan". Portal terhubung ke "Layanan Pelacakan" melalui konektor rakitan.

"API Gateway" menyediakan "API Publik", yang dibutuhkan oleh "Portal Pelacakan Pelanggan", dan portal juga terhubung ke "API Gateway" melalui konektor rakitan. "Sistem Manajemen Transportasi" menyediakan "API Kiriman", yang dibutuhkan oleh "API Gateway", dan gateway terhubung ke TMS melalui konektor rakitan.

"Sistem Manajemen Transportasi" menyediakan "API Tugas", yang dibutuhkan oleh "Aplikasi Mobile Sopir", dan aplikasi terhubung ke TMS melalui konektor rakitan. "Sistem Manajemen Gudang" menyediakan "API Inventaris", yang dibutuhkan oleh "Sistem Manajemen Transportasi", dan TMS terhubung ke WMS melalui konektor rakitan.

"Message Broker" menyediakan "Publikasi Peristiwa", yang dibutuhkan oleh "Sistem Manajemen Transportasi", dan TMS terhubung ke broker melalui konektor rakitan. "Message Broker" juga menyediakan "Antarmuka Peristiwa Pelacakan" dan "Antarmuka Peristiwa Notifikasi". "Layanan Pelacakan" membutuhkan "Antarmuka Peristiwa Pelacakan", dan "Layanan Notifikasi" membutuhkan "Antarmuka Peristiwa Notifikasi". Kedua komponen itu masing-masing terhubung ke "Message Broker" melalui konektor rakitan.

"Layanan Penagihan" menyediakan "API Penagihan", yang dibutuhkan oleh "Sistem Manajemen Transportasi", dan TMS terhubung ke "Layanan Penagihan" melalui konektor rakitan. "Adapter Pembayaran" menyediakan "API Pembayaran", yang dibutuhkan oleh "Layanan Penagihan", dan layanan penagihan terhubung ke "Adapter Pembayaran" melalui konektor rakitan.

"Gerbang Bea Cukai" menyediakan "API Bea Cukai", yang dibutuhkan oleh "Sistem Manajemen Transportasi", dan TMS terhubung ke "Gerbang Bea Cukai" melalui konektor rakitan. "Integrasi Kurir" menyediakan "API Kurir", yang juga dibutuhkan oleh "Sistem Manajemen Transportasi", dan TMS terhubung ke "Integrasi Kurir" melalui konektor rakitan.

Ringkasnya, "Sistem Manajemen Transportasi" adalah komponen pusat. Ia terhubung ke "Sistem Manajemen Gudang", "Message Broker", "Layanan Penagihan", "Gerbang Bea Cukai" dan "Integrasi Kurir" melalui antarmuka yang dibutuhkannya, dan ia menyediakan API yang digunakan oleh "API Gateway" dan "Aplikasi Mobile Sopir".
