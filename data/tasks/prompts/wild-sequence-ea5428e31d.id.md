Modelkan teks berikut sebagai diagram sekuens UML.

### Desain Tingkat Rendah

Desain tingkat rendah terdiri dari komponen-komponen berikut:


1. Pengguna membuat permintaan Http GET atau POST ke REST API, yang diteruskan ke RouteController
2. Controller menjalankan validasi dasar terhadap parameter input, seperti:

- source, destination & hops wajib ada pada permintaan get
- source & destination tidak boleh sama, dan landmarks tidak boleh kosong atau memuat source atau destination

3. Controller memanggil PlayersLocatorService dengan parameter yang sesuai
4. PlayersLocatorService memanggil InMemoryGraph, dengan memberikan nilai edges & vertices beserta bobotnya (weights)
5. InMemoryGraph memvalidasi nilai edges & vertices yang masuk pada graf
6. InMemoryGraph memeriksa apakah graf sudah ada di memori; jika belum, ia membuat graf dalam memori baru dengan nilai edges, vertices, dan weights yang diberikan.
7. InMemoryGraph mengembalikan objek graf ke PlayersLocatorService
8. PlayersLocatorService menjalankan validasi bisnis, seperti:

- Hops tidak boleh negatif
- Source, destination & landmarks harus ada di vertices graf dalam memori

9. Hasil validasi dikembalikan ke PlayersLocatorService
10. PlayersLocatorService memanggil GraphService untuk mencari rute dan bobot yang diminta berdasarkan parameter input
11. GraphService mengembalikan rute beserta bobotnya sebagai hasil
12. Daftar rute beserta bobot dipetakan ke model respons API
13. Model respons dikembalikan ke RouteController
14. RouteController memvalidasi model respons
15. Jika model respons valid, model tersebut dikembalikan sebagai JSON yang dibungkus dalam API Action Result; jika tidak, ProblemDetails JSON dikembalikan dengan rincian yang sesuai untuk setiap kesalahan, pengecualian, input tidak valid, atau rute yang tidak ditemukan untuk input yang valid
