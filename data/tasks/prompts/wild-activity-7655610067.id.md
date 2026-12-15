Modelkan teks berikut sebagai diagram aktivitas UML.

#### Otomatisasi dengan Operator

Bagian otomatisasi dari mesh bersifat opsional. Jika tidak ada otomatisasi, elemen proxy dan translator yang diperlukan harus dijalankan dan dipelihara dengan cara lain. Namun, dalam konteks Kubernetes, pola Operator memungkinkan peningkatan dan pengelolaan aplikasi secara otomatis.

![Otomatisasi dengan Operator dalam Lingkungan Kubernetes](diagrams/component/automation-architecture.puml){#fig:automation_architecture width=70%}

Operator (pengelola siklus hidup aplikasi, lihat {@sec:definitions}) pada {@fig:automation_architecture} memantau Kubernetes API untuk perubahan. Ketika deployment atau service dibuat, Operator meningkatkan elemen yang bersangkutan. "Peningkatan" berarti bahwa container tambahan disisipkan ke dalam deployment sebagai sidecar. Container tambahan tersebut berisi proxy dan translator. Proxy mengelola komunikasi masuk dan keluar, sedangkan translator mengelola transformasi kredensial dari dan ke DSL.


Untuk menentukan apakah suatu objek relevan bagi otomatisasi, operator menggunakan logika yang ditunjukkan pada {@fig:automation_relevant_parts}. Jika objek yang dimaksud bukan deployment (atau sumber daya lain yang dapat di-deploy, seperti "Stateful Set" atau "Daemon Set") atau service, maka objek tersebut tidak relevan bagi mesh. Jika objek tidak dikonfigurasi sebagai bagian dari mesh, maka otomatisasi juga berakhir di sini.

![Peningkatan Otomatis pada Deployment dan Service. Jika Operator memutuskan bahwa suatu objek relevan (lihat {@fig:automation_relevant_parts}), objek tersebut ditingkatkan sesuai dengan tipenya.](diagrams/sequences/automation-process.puml){#fig:automation_process short-caption="Peningkatan Otomatis pada Deployment dan Service" width=70%}

Sekuens yang meningkatkan deployment dan service ditunjukkan pada {@fig:automation_process}. Operator mendaftarkan "watcher" untuk deployment dan service pada Kubernetes API. Setiap kali deployment atau service dibuat atau diubah, operator menerima notifikasi. Kemudian, operator memeriksa apakah objek tersebut "relevan" dengan memeriksa apakah objek itu seharusnya menjadi bagian dari authentication mesh. Partisipasi ini dapat dikonfigurasi, dalam contoh Kubernetes, melalui anotasi, label, atau cara konfigurasi lainnya. Jika objek relevan, operator menyisipkan sidecar ke dalam deployment atau mengonfigurasi ulang service agar menggunakan proxy yang disisipkan sebagai target komunikasi jaringan.

Jika mesin otomatisasi menemui kesalahan, mesin tersebut mengandalkan Kubernetes untuk melakukan tindakan agar mencapai kondisi yang bermakna. Karena mesin berjalan di Kubernetes, jika terjadi kesalahan operasional, aplikasi akan dimulai ulang oleh Kubernetes. Pencatatan log sangat penting untuk menemukan kesalahan tersebut. Jika deployment dan service tidak dapat dimodifikasi, operator harus mencoba lagi pada siklus rekonsiliasi berikutnya.
