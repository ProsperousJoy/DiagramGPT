Layanan ojek online mengangkut satu penumpang dengan sepeda motor untuk jarak pendek di kota. Pengemudi di platform menerima tawaran perjalanan di aplikasi dan memutuskan apakah akan mengambilnya. Setelah setiap perjalanan, status pengemudi kembali menjadi tersedia.

Buatlah diagram proses BPMN tentang proses keputusan pengemudi ketika tawaran perjalanan masuk.

Proses dimulai dengan peristiwa awal "Tawaran perjalanan diterima". Pengemudi melakukan tugas "Tinjau titik jemput dan tarif", lalu membuat keputusan "Terima tawaran?". Cabang "ya" menuju "Menuju titik jemput", lalu "Antar penumpang", lalu "Konfirmasi tiba di tujuan", dan cabang ini berakhir pada titik penggabungan tanpa label. Cabang "tidak" menuju "Tolak tawaran" dan juga berakhir pada titik penggabungan yang sama. Dari titik penggabungan alur berlanjut ke "Perbarui status ketersediaan" dan berakhir pada peristiwa akhir "Pengemudi tersedia".
