Modelkan teks berikut sebagai diagram aktivitas UML.

### Siklus Fetch, Decode, Execute

Fungsi `cpu` menjalankan siklus fetch, decode, execute. Pertama, instruction pointer **mengambil** (fetch) sebuah instruksi dari kumpulan instruksi. Di sini, *kumpulan instruksi* adalah array instruksi yang di-encode sebagai word 16 bit, misalnya `[0xFF0D, 0xAB0A]`. Kemudian, instruksi tersebut **di-decode**, dan CPU **mengeksekusi** (execute)nya dengan melakukan tindakan yang sesuai. Terakhir, instruction pointer ditambah nilainya dan proses berlanjut hingga CPU berhenti.


Kami akan memberikan rincian lebih lanjut pada bagian-bagian berikut:
