Proses yang tersebar di dua kolam yang saling bertukar pesan, dengan lajur dan sub-proses terbuka. Buatlah diagram kolaborasi BPMN untuk proses ini.

Kolam teratas bernama "Kolam". Di dalamnya, proses dimulai pada "Event Mulai 1", bergerak ke "Tugas 1", lalu ke "Tugas 2", dan berakhir di "Event Selesai 1". Di bawahnya terdapat kolam kedua yang tidak bernama, dibagi menjadi dua lajur: "Lajur 1" di atas dan "Lajur 2" di bawah.

Di "Lajur 1", proses dimulai pada "Event Mulai 2" dan berlanjut ke "Tugas 3". "Tugas 3" menuju sub-proses terbuka "Sub-Proses Terbuka 1", yang dimulai dengan "Event Mulai 3", menjalankan "Tugas 4" dan berakhir di "Event Selesai 3". Setelah sub-proses ini, alur mencapai "Tugas 5", yang berakhir di "Event Selesai 2".

Di "Lajur 2", alur dari "Tugas 3" juga masuk ke sub-proses terbuka "Sub-Proses Terbuka 2", yang dimulai dengan "Event Mulai 4", menjalankan "Tugas 6" dan berakhir di "Event Selesai 4". Sub-proses ini diikuti oleh "Event Selesai 5".

Dua alur pesan menghubungkan kedua kolam. "Alur Pesan 1" berjalan dari "Tugas 1" di kolam teratas menuju "Tugas 3" di kolam kedua. "Alur Pesan 2" berjalan dari "Tugas 5" di kolam kedua kembali ke "Tugas 2" di kolam teratas.
