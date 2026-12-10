Ojek online adalah platform pemesanan perjalanan regional kecil dengan aplikasi penumpang dan bagian belakang yang terdiri dari beberapa layanan. Bagian belakang memiliki layanan perjalanan yang mengoordinasikan perjalanan, layanan pencocokan yang mencari pengemudi terdekat, layanan pembayaran yang berhubungan dengan dompet, dan adaptor peta yang membungkus penyedia peta eksternal.

Buatlah diagram komponen UML tentang platform pemesanan ojek.

Komponennya adalah "Aplikasi penumpang", "Layanan perjalanan", "Layanan pencocokan", "Layanan pembayaran", dan "Adaptor peta". Setiap komponen menawarkan atau membutuhkan antarmuka kecil, yang digambarkan sebagai node terpisah. "Layanan perjalanan" menyediakan antarmuka "IRideRequest", "Layanan pencocokan" menyediakan "IMatching", "Layanan pembayaran" menyediakan "IPayment", dan "Adaptor peta" menyediakan "IMap". "Aplikasi penumpang" membutuhkan "IRideRequest". "Layanan perjalanan" membutuhkan "IMatching" dan "IPayment", dan "Layanan pencocokan" membutuhkan "IMap".

Komponen-komponen tersebut juga dihubungkan dengan tautan perakitan, yang selalu berawal dari komponen yang menggunakan komponen lain. "Aplikasi penumpang" dirakit dengan "Layanan perjalanan". "Layanan perjalanan" dirakit dengan "Layanan pencocokan" dan dengan "Layanan pembayaran". "Layanan pencocokan" dirakit dengan "Adaptor peta".
