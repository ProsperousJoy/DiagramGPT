Modelkan teks berikut sebagai diagram komponen UML.

## Struktur basis kode

Pustaka utama `libhyperon.rlib` ditulis dalam bahasa Rust, dan berisi API inti yang dapat digunakan dari proyek Rust lain. Kode sumber pustaka ini dibagi menjadi tiga crate yang terletak di direktori [./hyperon-common](./hyperon-common),
[./hyperon-atom](./hyperon-atom), dan [./lib](./lib). Ini adalah proyek Rust biasa yang dapat dibangun dan diuji menggunakan alat Cargo.

Crate [./hyperon-common](./hyperon-common) berisi berbagai utilitas,
koleksi yang berbeda, serta implementasi referensi.
Crate [./hyperon-atom](./hyperon-atom) berisi API inti yang dapat diimpor oleh penyedia modul bawaan pihak ketiga. Crate [./lib](./lib) berisi implementasi atomspace MeTTa dan interpreter.

Untuk menyediakan API bagi platform dan bahasa selain Rust, tersedia pustaka ekspor C API `libhyperonc`. Kode sumber pustaka ini terletak di direktori [./c](./c). Pustaka ini berisi binding Rust C API dan bergantung pada pustaka `libhyperon.rlib`. Pustaka native dikompilasi menggunakan Cargo, dan header C dihasilkan menggunakan alat cbindgen.

Kode sumber pustaka integrasi Python terletak di direktori [./python](./python). Pustaka ini terdiri dari dua bagian utama. Bagian pertama adalah pustaka Python native `libhyperonpy` yang ditulis menggunakan
[pybind11](https://github.com/pybind/pybind11); pustaka ini mengubah pemanggilan API Python menjadi pemanggilan C API dan sebaliknya. Bagian kedua adalah pustaka Python `hyperon`, yang menggunakan `libhyperonpy` sebagai proxy untuk pemanggilan C API.

Semua komponen yang bergantung pada `libhyperonc` dibangun menggunakan alat build [CMake](https://cmake.org/) agar dependensi dapat dikelola secara otomatis.

Diagram di bawah ini menunjukkan komponen utama dan dependensi di antara keduanya:
