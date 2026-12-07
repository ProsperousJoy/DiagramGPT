Bank Pesisir Nusantara adalah bank pembangunan daerah fiktif yang dimiliki pemerintah provinsi. Kantor cabang utamanya memberikan kredit usaha kecil, seperti Kredit Usaha Rakyat (KUR), kepada pedagang, nelayan dan pemilik bengkel. Nasabah mengajukan permohonan secara daring atau di kantor cabang, dan staf kantor cabang, catatan sipil Dukcapil dan sistem riwayat kredit SLIK milik OJK ikut serta dalam proses kredit.

Buatlah diagram use case UML tentang "Sistem Kredit Usaha Kecil", yang menampilkan aktor mana yang menggunakan use case mana dan bagaimana use case saling berhubungan.

Batas sistem adalah "Sistem Kredit Usaha Kecil". Di dalamnya terdapat use case "Ajukan permohonan kredit", "Daftarkan permohonan", "Verifikasi identitas", "Periksa SLIK", "Survei agunan", "Analisis Kredit", "Setujui kredit", "Minta persetujuan komite", "Tolak permohonan", "Tandatangani perjanjian kredit", "Daftarkan asuransi jiwa kredit", "Cairkan kredit", "Buat jadwal angsuran" dan "Bayar angsuran".

Aktor "Nasabah" berada di luar batas sistem. Ia berasosiasi dengan tiga use case: "Ajukan permohonan kredit", "Tandatangani perjanjian kredit" dan "Bayar angsuran".

Aktor "Pegawai Bank" adalah aktor umum, dan enam aktor diturunkan darinya melalui panah generalisasi yang mengarah ke "Pegawai Bank". Keenam aktor itu adalah "Layanan Nasabah", "Account Officer", "Analis Kredit", "Kepala Cabang", "Administrasi Kredit" dan "Teller".

Setiap aktor khusus berasosiasi dengan use case yang dijalankannya. "Layanan Nasabah" berasosiasi dengan "Daftarkan permohonan". "Account Officer" berasosiasi dengan "Survei agunan". "Analis Kredit" berasosiasi dengan "Analisis Kredit". "Kepala Cabang" berasosiasi dengan "Setujui kredit" dan dengan "Tolak permohonan". "Administrasi Kredit" berasosiasi dengan "Cairkan kredit" dan dengan "Daftarkan asuransi jiwa kredit". "Teller" berasosiasi dengan "Bayar angsuran".

Aktor "Komite Kredit" berasosiasi dengan use case "Minta persetujuan komite". Aktor eksternal "Dukcapil" berasosiasi dengan "Verifikasi identitas", dan aktor eksternal "OJK SLIK" berasosiasi dengan "Periksa SLIK".

Beberapa relasi ada di antara use case. "Daftarkan permohonan" menyertakan "Verifikasi identitas", artinya pendaftaran selalu menjalankan pemeriksaan identitas. "Analisis Kredit" menyertakan "Periksa SLIK", sehingga analisis kredit selalu menjalankan pemeriksaan SLIK. "Cairkan kredit" menyertakan "Buat jadwal angsuran", sehingga setiap pencairan menghasilkan jadwalnya.

Dua use case memperluas "Setujui kredit". Use case "Minta persetujuan komite" memperluas "Setujui kredit", karena kredit yang lebih besar menambahkan langkah komite pada persetujuan. Use case "Tolak permohonan" juga memperluas "Setujui kredit", karena penolakan adalah varian dari hasil persetujuan. Dalam kedua kasus, panah mengarah dari use case yang memperluas ke "Setujui kredit".

Use case "Tandatangani perjanjian kredit" tidak memiliki relasi dengan use case lain selain asosiasinya dengan "Nasabah".
