Universitas Cahaya Nusantara (UCN) menyimpan data calon mahasiswa, mahasiswa, program studi, dokumen, nilai tes, dan pembayaran selama penerimaan. Buatlah diagram kelas UML dari model data inti penerimaan.

Kelas abstrak "Orang" menjadi generalisasi dari empat kelas: "Calon mahasiswa", "Mahasiswa", "Staf PMB", dan "Dosen penilai", yang masing-masing mewarisi darinya.

Kelas "Pendaftaran" adalah kelas utama. "Calon mahasiswa" "mengirimkan" "Pendaftaran" (asosiasi). "Pendaftaran" "berisi" objek "Dokumen" (komposisi berlabel "berisi"). Label asosiasi lainnya menggambarkan relasi berikutnya: "Pendaftaran" "mendaftar ke" "Program studi", "dibayar oleh" "Pembayaran", dan "memiliki" "Nilai tes". Setelah diterima, "Pendaftaran" "menjadi" "Mahasiswa". "Staf PMB" "memverifikasi" pendaftaran, dan "Dosen penilai" "mencatat" nilai tes. "Pendaftaran" memiliki dependensi berlabel "memiliki status" ke enumerasi "Status pendaftaran".

Kelas "Fakultas" melakukan agregasi terhadap kelas "Program studi", berlabel "menawarkan".

Model ini mencakup seluruh rekam penerimaan: dokumen calon mahasiswa, nilai tes yang diambil untuk setiap pendaftaran, dan pembayaran yang melunasi biaya pendaftaran. Diagram menampilkan peran bersama "Orang" di bagian atas dan peran spesifik setiap partisipan di bawah.
