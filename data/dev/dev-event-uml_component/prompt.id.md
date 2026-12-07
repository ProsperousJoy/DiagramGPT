Tiket Nusa adalah penyelenggara kecil yang menjual tiket konser dan festival. Aplikasi tiketnya dibangun dari beberapa komponen: portal tiket yang digunakan pembeli, layanan pesanan, adaptor pembayaran, pembuat tiket, layanan notifikasi, dan aplikasi pemindai gerbang.

Buatlah diagram komponen UML tentang sistem tiket.

Komponennya adalah "Portal tiket", "Layanan pesanan", "Adaptor pembayaran", "Pembuat tiket", "Layanan notifikasi", dan "Pemindai gerbang". Setiap komponen menawarkan atau membutuhkan antarmuka kecil, yang digambarkan sebagai node terpisah. "Layanan pesanan" menyediakan antarmuka "IOrder", dan "Adaptor pembayaran" menyediakan "IPayment". "Pembuat tiket" menyediakan "ITicket" dan juga menyediakan "IValidate". "Layanan notifikasi" menyediakan "INotify". "Portal tiket" membutuhkan "IOrder", "Layanan pesanan" membutuhkan "IPayment" dan "ITicket", "Pembuat tiket" membutuhkan "INotify", dan "Pemindai gerbang" membutuhkan "IValidate".

Komponen-komponen tersebut juga dihubungkan dengan tautan perakitan, yang selalu berawal dari komponen yang menggunakan komponen lain. "Portal tiket" dirakit dengan "Layanan pesanan", dan "Layanan pesanan" dirakit dengan "Adaptor pembayaran" serta dengan "Pembuat tiket". "Pembuat tiket" dirakit dengan "Layanan notifikasi", dan "Pemindai gerbang" dirakit dengan "Pembuat tiket".
