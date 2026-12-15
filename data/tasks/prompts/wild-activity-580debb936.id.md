Modelkan teks berikut sebagai diagram aktivitas UML.

# Arsitektur Berlapis

Diagram di atas adalah aplikasi monolit yang tipikal, yang mengambil data dari sumber data dan menampilkannya kepada pengguna melalui antarmuka tertentu, dalam hal ini web browser.
Pertama, aplikasi disusun untuk memuat `View`, yaitu elemen antarmuka pengguna yang sebenarnya, dalam hal ini daftar item yang ditampilkan di browser.
Aplikasi juga memiliki lapisan `Presentation` yang berisi logika untuk menggerakkan UI tersebut.
Di sini, setiap kali web browser dimuat, sebuah metode dipanggil untuk mengambil semua data orang dan mengisi browser dengan data tersebut.
Kemudian ada lapisan `Repository`, yang di sini disebut PersonRepository, yaitu repository yang bertanggung jawab untuk
berinteraksi dengan Service yang bisa berupa penyimpanan data.
Lapisan paling bawah adalah lapisan `Service`, yang menyediakan data bagi aplikasi; ini bisa berupa database, API, atau penyimpanan data apa pun.
Saat ini, service aplikasi menggunakan array data yang ditulis langsung (hardcoded).
