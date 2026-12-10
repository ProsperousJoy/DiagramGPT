Kantor Penanaman Modal dan Pelayanan Terpadu Satu Pintu (DPMPTSP) Kabupaten Sleman menerbitkan persetujuan bangunan gedung (PBG). Buatlah diagram kelas UML dari model data inti sebuah permohonan izin.

Kelas abstrak "Petugas" menjadi generalisasi dari empat kelas: "Petugas loket", "Verifikator teknis", "Pemeriksa lapangan", dan "Kepala kantor", yang masing-masing mewarisi darinya.

Kelas "Permohonan izin" adalah kelas utama. "Pemohon" "mengajukan" permohonan tersebut (asosiasi berlabel "mengajukan"). "Permohonan izin" "berisi" objek "Dokumen" (komposisi berlabel "berisi"). Permohonan tersebut "berkaitan dengan" sebuah "Bangunan" dan "memiliki status", yaitu enumerasi "Status permohonan". Permohonan "diverifikasi oleh" "Verifikator teknis" dan "membutuhkan" sebuah "Pemeriksaan" (asosiasi). "Pemeriksaan" "dilakukan oleh" "Pemeriksa lapangan". Permohonan "dilunasi melalui" sebuah "Pembayaran" dan "menghasilkan" sebuah "Izin". "Kepala kantor" "menandatangani" "Izin".

Setiap kelas petugas merupakan jenis petugas khusus yang menangani sebagian permohonan, sehingga diagram menampilkan peran bersama petugas di bagian atas dan tanggung jawab spesifiknya di bawah. Kelas "Dokumen" menunjukkan berkas yang diunggah dan termasuk dalam satu permohonan.
