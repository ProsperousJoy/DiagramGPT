Modelkan teks berikut sebagai sebuah view ArchiMate.

Format jurnal transaksi register kas yang sebenarnya dari satu mesin kasir dapat direpresentasikan sebagai "SAF-T Cash register" atau "XBRL". Setidaknya untuk SAF-T, persyaratannya adalah jurnal dibuat di dalam mesin kasir itu sendiri (entri harus ditandatangani secara digital dengan kunci yang dikenal oleh mesin kasir tersebut).

Rincian arsitektur aplikasi yang menyediakan layanan "cash sales report" berada di luar cakupan model ini, tetapi view ini menunjukkan satu kemungkinan: diasumsikan bahwa sistem ERP perlu melacak setiap transaksi mesin kasir dan melakukannya dengan mengakses, menyimpan, serta mengagregasi jurnal dari setiap mesin kasir. Informasi ini selanjutnya dapat disediakan melalui layanan "cash sales report".

Mesin kasir itu sendiri dapat dikelola oleh sebuah komponen aplikasi pusat, yang mungkin merupakan bagian dari ERP atau terintegrasi dengan ERP, atau dapat menyediakan layanan "cash sales report" tanpa melalui ERP. Rincian ini diserahkan kepada implementor dan berada di luar cakupan analisis ini.
