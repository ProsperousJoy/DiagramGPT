Modelkan teks berikut sebagai diagram sekuens UML.

#### Manajemen Relasi

Diagram ini menggambarkan sinkronisasi identitas dan manajemen perangkat.
 - Seorang administrator membuat perangkat di GCP IoT Core menggunakan device manager.
 - Setelah dibuat, identitas perangkat otomatis disinkronkan ke ForgeRock Platform.
 - Administrator kemudian dapat mengelola relasi antara pengguna dan perangkat di ForgeRock Platform atau mengubah konfigurasi perangkat, dan perubahan tersebut akan otomatis disinkronkan antara ForgeRock dan GCP.
 - Seorang pengguna dapat meminta akses ke suatu perangkat atau ke sumber daya perangkat tersebut.
 - Akses diotorisasi oleh ForgeRock Platform berdasarkan relasi yang ada antara pengguna dan perangkat.
