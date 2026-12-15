Modelkan teks berikut sebagai diagram sekuens UML.

### Perilaku pertukaran pesan dinamis pada antarmuka CMP hilir dan antarmuka PKCS#10/X.509 hulu

Pada kasus PKCS#10, komunikasi hulu (menuju CA) bersifat sinkron.
Berikut gambaran tentang instansiasi dan pertukaran pesan
antara komponen CMP RA, antarmuka hilir, dan antarmuka hulu:


1.	"Configuration Interface" mengaktifkan "Downstream Interface" saat menginstansiasi "RA Component" dengan memanggil metode instantiateP10X509CmpRaComponent().
2.	"Downstream Interface" mengirim CMP p10cr yang di-encode DER sebagai array byte ke "RA Component" dengan memanggil metode Function<byte[], byte[]>.
3.	"RA Component" mengaktifkan "Upstream Interface" dengan memanggil metode upstreamP10X509Exchange dengan array byte yang berisi CSR PKCS#10 yang di-encode DER dan sebuah certificate profile.
4.	"Upstream Interface" memproses permintaan tersebut, dan mengembalikan array byte yang berisi respons sertifikat X.509 ke "RA Component."
5.	"RA Component" kemudian merespons pemanggilan metode Function<byte[], byte[]> dari "Downstream Interface" pada langkah 2 dengan respons berupa array byte yang berisi pesan CMP cp.
Secara keseluruhan, diagram ini merinci pemanggilan metode dan pertukaran pesan yang terlibat dalam interaksi antara "Configuration Interface," "Downstream Interface," "RA Component," dan "Upstream Interface" untuk operasi manajemen sertifikat.
