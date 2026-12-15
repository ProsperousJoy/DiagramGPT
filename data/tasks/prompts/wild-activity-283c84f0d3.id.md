Modelkan teks berikut sebagai diagram aktivitas UML.

### Use Case Impor Purchase Order

**Nama use case:** *Purchase Order Import*  
**Deskripsi use case:** *Purchase Order yang dikirim oleh sistem Customer diimpor oleh aplikasi.*

**Aktor:** *Customer System*  

**Prasyarat:** *Customer harus telah dikonfigurasi di dalam aplikasi (microservice lain)*

**Pascakondisi:** *Setelah impor berhasil, semua baris pesanan (order lines) ada di dalam aplikasi, dan layanan lain diberi tahu mengenai hal tersebut.*


**Skenario utama:**

	1. Pesan dengan PO (termasuk OrderLines) diterima
	2. Data divalidasi:
		2.1 Customer ada (microservice lain memiliki konfigurasi ini)
		2.2 Pihak kolaborasi dapat diproses (hanya Supplier, atau Supplier dan Factory)
		2.3 Buat pihak (Supplier/Factory) di sistem lain
		2.4 Semua atribut yang wajib ada

	3. Periksa apakah PO sudah ada di dalam sistem
		(Jika belum ada)
		3.1a Buat PO beserta Lines di dalam sistem
		3.2a Buat alamat
		3.3a Buat pengguna (microservice lain)
		3.4a Munculkan event Order placed (informasi ini harus dikirim ke sistem lain)

		(Jika sudah ada)
		3.1b Perbarui PO dan Lines yang ada, buat lines baru (lines lama tidak dihapus, tetapi dapat dibatalkan)
		3.2b Hitung selisih atribut
		3.3 Munculkan event Order updated (informasi ini harus dikirim ke sistem lain)

	4. Impor PO harus dicatat (termasuk kemungkinan kesalahan) untuk analisis lebih lanjut
	

**Persyaratan tambahan:**
*Impor Purchase Order harus dicatat di dalam sistem agar semua impor dan kemungkinan kesalahan dapat dilacak.*


**Skenario alternatif:**

	1. Customer tidak ada -> Impor gagal
