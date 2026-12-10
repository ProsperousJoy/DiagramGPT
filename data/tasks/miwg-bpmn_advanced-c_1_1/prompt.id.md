Proses persetujuan faktur yang diambil dari contoh mesin alur kerja, dengan nama tugas dalam bahasa Jerman dan Inggris, tiga objek data, dan loop peninjauan. Buatlah diagram proses BPMN untuk proses ini.

Proses dimulai dengan "Faktur diterima" dan berpindah ke tugas pengguna "Tugaskan Pemberi Persetujuan". Objek data "pemberi persetujuan" dihubungkan dengan "Tugaskan Pemberi Persetujuan". Alur kemudian menuju tugas pengguna "Setujui Faktur", yang dihubungkan dengan objek data "disetujui".

Dari "Setujui Faktur", alur mencapai gateway eksklusif "Faktur disetujui?". Jika faktur disetujui, proses berlanjut ke "Siapkan Transfer Bank", lalu ke tugas layanan "Arsipkan Faktur", dan berakhir di "Faktur diproses". Jika faktur tidak disetujui, tugas pengguna "Klarifikasi tagihan" dilakukan, dan tugas itu dihubungkan dengan objek data "diklarifikasi". Setelah itu, gateway eksklusif "Peninjauan berhasil?" menentukan langkah berikutnya. Jika peninjauan berhasil, alur kembali ke "Setujui Faktur". Jika tidak, proses berakhir di "Faktur tidak diproses".

Gambarlah proses sebagai satu alur tanpa kolam, dengan loop dari "Peninjauan berhasil?" kembali ke "Setujui Faktur", dan tampilkan setiap objek data di samping tugas yang dihubungkannya.
