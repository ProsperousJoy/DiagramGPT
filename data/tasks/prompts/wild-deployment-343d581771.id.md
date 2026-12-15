Modelkan teks berikut sebagai diagram deployment UML.

### 🎨 Mengubah warna tombol

Server Anda menyajikan HTML ke browser, yang menampilkan dua tombol. Kedua tombol saat ini memiliki warna jelek yang sama dengan latar belakang, dan Anda memiliki dua tugas terpisah: satu tugas untuk mengubah tombol pertama menjadi oranye dan tugas lain untuk membuat tombol kedua menjadi hijau. (Perhatikan bahwa ini adalah contoh sederhana ― bayangkan bahwa ini adalah dua tugas kompleks yang terpisah.)

Sekarang bayangkan dua pengembang berbeda masing-masing telah menyelesaikan salah satu tugas, dan Anda sekarang men-deploy versi server yang baru dan diperbarui ke lingkungan staging. Anda sangat terkejut ketika mendapati bahwa entah bagaimana latar belakang seluruh halaman tiba-tiba berubah menjadi merah muda. Setiap pengembang mengatakan bahwa mereka tidak membuat perubahan tersebut, namun perubahan itu tetap ada. (Di sini, perubahan latar belakang menjadi merah muda menandakan perubahan yang tidak diinginkan, yang memengaruhi produk secara signifikan dan terlihat jelas, serta tidak dilakukan dengan sengaja.)

Salah satu cara untuk mengurangi situasi ini adalah dengan menguji setiap fitur secara terpisah, di dalam deployment staging-nya sendiri, dan memverifikasi perubahan mana yang membuat latar belakang halaman menjadi merah muda. Idealnya, Anda memeriksa setiap fitur sebelum menggabungkannya ke produk akhir (misalnya menggabungkannya ke branch `master`).

Untuk memeriksa setiap fitur sebelum digabungkan, setiap pengembang harus membangun versi server yang baru dan menyiapkan semua layanan yang diperlukan: [_nginx_](https://www.nginx.com), [*Postgres*](https://www.postgresql.org), [*Redis*](https://redis.io). Pengembang juga harus mengelola akses ke lingkungan yang telah disiapkan ― menyiapkan sertifikat SSL, menyiapkan subdomain, memastikan database tidak terekspos, dan memastikan koneksi antar komponen aman dan terautentikasi.

Ini adalah **beban yang sangat besar** hanya untuk menguji warna sebuah tombol. Perlu dicatat bahwa sebagian besar pekerjaan yang dijelaskan itu akan sama untuk sebagian besar fitur ― mengubah arsitektur deployment adalah tugas yang relatif jarang di kebanyakan proyek. Database, load balancing, caching, dan proxying akan disiapkan dengan cara yang hampir sama untuk sebagian besar staging khusus fitur. Server itu sendiri kemungkinan juga dikompilasi dengan cara yang persis sama untuk sebagian besar fitur.

_Octopod_ bertujuan untuk memisahkan bagian-bagian umum dari pembuatan dan deployment sebuah staging.

Jika pengembang menggunakan _Octopod_ untuk men-deploy staging, satu-satunya hal yang dibutuhkan dari mereka adalah menentukan hash commit git di _Web UI_ _Octopod_. Infrastruktur bersama (ditampilkan dalam warna **biru**) yang sama di seluruh staging yang berbeda tidak memerlukan pengaturan tambahan. Satu-satunya perbedaan antara dua staging fitur tombol tersebut adalah server aktual yang perlu mengubah warna. Dan server itu kemungkinan besar juga dibangun dengan cara yang seragam, sehingga dapat dilakukan secara otomatis.
