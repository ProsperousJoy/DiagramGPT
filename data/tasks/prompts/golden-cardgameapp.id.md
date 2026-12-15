Modelkan teks berikut sebagai diagram kelas UML.

Anda sedang merancang aplikasi permainan kartu untuk klub-klub di Jerman. Anda memikirkan struktur data sistem secara lebih rinci. Anda telah menerima spesifikasi sistem berikut dari pelanggan:
Sebuah permainan terdiri dari 4 pemain, sebuah tumpukan kartu (deck), dan sebuah tabel skor. Sebuah deck terdiri dari hingga 48 kartu. Kartu memiliki metode perbandingan untuk tinggi kartu, yang dapat mengembalikan nilai lebih rendah, sama, atau lebih tinggi. Jenis kartu (suit) adalah wajik (diamonds), hati (hearts), sekop (spades), dan keriting (clubs).
Tabel skor terdiri dari sejumlah putaran (round), dengan setiap putaran berisi pemain pemenang dan nilai poin. Sebuah putaran dapat berupa jack round sekaligus solo round. Selain itu, solo wajib (mandatory solo round) merupakan kasus khusus dari solo round. Solo round memiliki satu jenis solo, yang dapat berupa solo trump, solo jack, atau solo queen. Selain itu, solo round memiliki tepat satu pemain solo.
Setiap objek memiliki atribut ID unik, yang memastikan bahwa objek tersebut dapat ditemukan.
