Proses yang sub-prosesnya diinterupsi oleh event yang melekat pada tepinya, sehingga alur dapat keluar dari sub-proses lebih awal. Buatlah diagram proses BPMN untuk proses ini.

Proses dimulai pada "Event Mulai", menuju "Tugas 1", lalu masuk ke sub-proses tertutup "Sub-Proses Tertutup". Ketika sub-proses selesai secara normal, alur berlanjut ke "Tugas 2" lalu ke "Event Selesai 1".

Dua event batas dilekatkan pada tepi "Sub-Proses Tertutup" dan mengamatinya selama berjalan. Event batas yang tidak menginterupsi, "Event Menengah Batas Pesan Tidak Menginterupsi", menuju "Tugas 3", yang kemudian berakhir di "Event Selesai 1", sementara sub-proses tetap berjalan. Event batas yang menginterupsi, "Event Menengah Batas Eskalasi Menginterupsi", menghentikan sub-proses dan menuju "Tugas 4", yang berakhir di "Event Selesai 2".

Gambarlah kedua event batas pada tepi bawah sub-proses, dan tunjukkan masing-masing keluar dari sub-proses melalui jalurnya sendiri.
