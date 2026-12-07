ArchiSurance adalah perusahaan asuransi fiktif yang terbentuk dari penggabungan tiga perusahaan asuransi yang sebelumnya independen: Home & Away, yang menjual asuransi pemilik rumah dan asuransi perjalanan; PRO-FIT, yang menjual asuransi otomotif; dan Legally Yours, yang menjual asuransi biaya hukum. Setiap perusahaan terdahulu kini menjadi divisi dengan back office-nya sendiri, dan ArchiSurance menjual langsung kepada nasabah melalui cetak, web, dan pemasaran langsung.

Buatlah tampilan Perilaku Aplikasi ArchiMate tentang fungsi-fungsi aplikasi administrasi polis Home & Away dan objek data yang digunakannya untuk membuat polis asuransi.

Tampilan ini menampilkan objek data "Data Permintaan Asuransi", objek data "Data Polis Asuransi", komponen aplikasi "Administrasi Polis Home & Away", fungsi aplikasi "Pembuatan Polis", fungsi aplikasi "Simpan Polis", fungsi aplikasi "Hitung Risiko", fungsi aplikasi "Hitung Premi", fungsi aplikasi "Buat Polis", objek data "Data Berkas Nasabah" dan layanan aplikasi "Layanan Pembuatan Polis".

"Administrasi Polis Home & Away" merealisasikan "Layanan Pembuatan Polis". "Simpan Polis" mengakses "Data Berkas Nasabah". "Hitung Risiko" memicu "Hitung Premi". "Hitung Risiko" mengakses "Data Permintaan Asuransi". "Hitung Premi" memicu "Buat Polis". "Buat Polis" memicu "Simpan Polis". "Buat Polis" mengakses "Data Polis Asuransi".
