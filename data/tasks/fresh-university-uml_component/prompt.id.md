Universitas Cahaya Nusantara (UCN) menjalankan sistem penerimaannya dari beberapa komponen yang saling terhubung. Buatlah diagram komponen UML tentang bagaimana PMB Portal terhubung dengan sistem lain.

Komponennya adalah "PMB Portal", "SIAKAD", "Gerbang pembayaran", "Penyimpanan dokumen", "Layanan notifikasi", "Konektor PDDikti", dan "Basis data calon mahasiswa". Setiap antarmuka yang disediakan digambar sebagai lollipop pada komponennya dan setiap antarmuka yang dibutuhkan sebagai socket, dan setiap assembly menghubungkan antarmuka yang dibutuhkan dengan antarmuka yang disediakan.

"PMB Portal" membutuhkan empat antarmuka: "API pembayaran", "API penyimpanan", "API notifikasi", dan "Data calon mahasiswa". "API pembayaran" yang disediakan oleh "Gerbang pembayaran" terhubung ke portal melalui antarmuka tersebut. "API penyimpanan" disediakan oleh "Penyimpanan dokumen", "API notifikasi" oleh "Layanan notifikasi", dan "Data calon mahasiswa" oleh "Basis data calon mahasiswa". Keempat penyedia tersebut masing-masing terhubung ke "PMB Portal" melalui assembly.

"PMB Portal" juga membutuhkan "API mahasiswa" yang disediakan oleh "SIAKAD", sehingga portal terhubung ke SIAKAD melalui assembly. "SIAKAD" pada gilirannya membutuhkan "API pelaporan" yang disediakan oleh "Konektor PDDikti", dan SIAKAD terhubung ke Konektor PDDikti melalui assembly.
