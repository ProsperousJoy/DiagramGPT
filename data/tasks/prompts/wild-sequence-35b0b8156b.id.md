Modelkan teks berikut sebagai diagram sekuens UML.

#### Alur Protokol

Diagram berikut menunjukkan alur protokol OAuth 2.1 yang abstrak.


Istilah abstrak di sini harus dipahami secara harfiah, karena deskripsi langkah-langkah alur protokol sangat sulit dipahami:

1. Pertama, client meminta otorisasi dari resource owner.
2. Selanjutnya, resource owner memberikan otorisasi kepada client yang meminta. Setelah otorisasi berhasil oleh resource owner, client menerima sebuah authorization grant, yaitu kredensial yang merepresentasikan otorisasi resource owner. Hal ini dinyatakan oleh tipe authorization grant konkret (varian alur protokol) yang dijelaskan pada bagian berikut.
3. Client meminta access token dengan melakukan autentikasi kepada authorization server dan dengan menyerahkan authorization grant.
4. Authorization server melakukan autentikasi terhadap client dan memvalidasi authorization grant, dan jika valid, menerbitkan access token.
5. Client meminta protected resource dari resource server dan melakukan autentikasi dengan menyerahkan access token.
6. Resource server memvalidasi access token, dan jika valid, menyajikan informasi yang diminta.

Hal ini akan lebih jelas jika kita melihat varian alur protokol konkret, yang disebut _authorization grants_.
