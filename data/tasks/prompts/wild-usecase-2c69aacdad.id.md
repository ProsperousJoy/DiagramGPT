Modelkan teks berikut sebagai diagram use case UML.

## Solusi

Ikhtisar logis yang disederhanakan menyebutkan ada dua pihak yang terlibat, `Sender` dan `Receiver`, dan mereka hanya melakukan dua hal sederhana, yaitu `Post` atau `Get`.
Sender melakukan `Post` terhadap `hot_potato` (yaitu informasi rahasia) dan `secret_password` untuk mengenkripsi/mendekripsinya.
`System` mengembalikan `unique_id` tempat hot_potato dapat diambil.
Sender memberikan ID dan secret_password kepada Receiver, yang kemudian membuka kunci dan menghapus hot_potato.


Implementasinya ditulis sebagai aplikasi web `Sinatra` dengan kelas `PotatoCollection` yang menyertakan `Singleton` untuk menginisialisasi hash dalam memori, di mana `unique_id` menjadi kunci hash dan nilainya adalah hash lain:

```ruby
{msg: encrypted, salt: salt, iv: iv, ttl: end_of_life}
```

Inisialisasi PotatoCollection juga memulai pekerjaan latar belakang asinkron `SuckerPunch::Job` yang setiap 60 detik memanggil metode `PotatoCollection.check_ttl` untuk menghapus semua hot_potato yang ttl-nya telah habis.

![diagrams/hot_potato-class/hot_potato-class_diagram.png](diagrams/hot_potato-class/hot_potato-class_diagram.png)
