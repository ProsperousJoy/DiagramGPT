Proses yang tersebar di dua kolam yang saling bertukar pesan, dengan lajur dan sub-proses terbuka. Buatlah diagram kolaborasi BPMN untuk proses ini.

Kolam pertama bernama "Kolam 1" dan memiliki satu lajur, "Lajur 1". Di dalam lajur itu, proses dimulai pada "Event Mulai 1", bergerak ke "Tugas 1", lalu ke "Tugas 2", dan berakhir di "Event Selesai 1".

Kolam kedua bernama "Kolam 2" dan memiliki dua lajur, "Lajur 2" dan "Lajur 3". Di "Lajur 2", proses dimulai pada "Event Mulai 2" dan berlanjut ke "Tugas 3". "Tugas 3" menuju sub-proses terbuka "Sub-Proses Terbuka 1", yang dimulai dengan "Event Mulai 3", menjalankan "Tugas 4" dan berakhir di "Event Selesai 3". Setelah sub-proses ini, alur mencapai "Tugas 5", yang berakhir di "Event Selesai 2".

Di "Lajur 3", alur dari "Tugas 3" juga masuk ke sub-proses terbuka "Sub-Proses Terbuka 2", yang dimulai dengan "Event Mulai 4", menjalankan "Tugas 6" dan berakhir di "Event Selesai 4". Sub-proses ini diikuti oleh "Event Selesai 5".

Dua alur pesan menghubungkan kedua kolam. "Alur Pesan 1" berjalan dari "Tugas 1" di "Kolam 1" menuju "Tugas 3" di "Kolam 2". "Alur Pesan 2" berjalan dari "Tugas 5" di "Kolam 2" kembali ke "Tugas 2" di "Kolam 1".
