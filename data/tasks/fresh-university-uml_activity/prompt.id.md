Universitas Cahaya Nusantara (UCN) memproses pendaftaran mahasiswa baru melalui kantor PMB. Buatlah diagram aktivitas UML dari alur pendaftaran, dengan satu swimlane untuk setiap peran yang terlibat.

Alur dimulai di swimlane "Calon mahasiswa" dengan initial node. Calon mahasiswa melakukan "Daftar secara daring" lalu "Unggah dokumen". Kedua aktivitas tersebut diikuti oleh merge node yang juga menerima alur dari "Minta perbaikan", sehingga calon mahasiswa dapat kembali ke titik tersebut.

Di swimlane "Staf PMB", aktivitas "Verifikasi dokumen" menuju decision node. Jika alur berlabel "dokumen belum lengkap", staf melakukan "Minta perbaikan" dan alur kembali ke merge node. Jika alur berlabel "dokumen valid", fork node memecah alur menjadi dua jalur paralel. Jalur pertama adalah "Bayar biaya pendaftaran" di swimlane Calon mahasiswa, yang dilanjutkan ke "Konfirmasi pembayaran" di swimlane "Petugas keuangan". Jalur kedua adalah "Nilai calon mahasiswa" di swimlane "Dosen penilai". Kedua jalur bertemu di join node pada swimlane Staf PMB.

Setelah join, staf "Umumkan hasil" dan calon mahasiswa melakukan "Daftar ulang". Swimlane "Petugas BAAK" kemudian menjalankan "Terbitkan NIM", yang berakhir di activity final node.
