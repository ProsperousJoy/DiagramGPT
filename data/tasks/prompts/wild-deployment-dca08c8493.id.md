Modelkan teks berikut sebagai diagram deployment UML.

# Haskell Debug Adapter

[Debug adapter](https://microsoft.github.io/debug-adapter-protocol/) untuk sistem debugging Haskell.

Pengembangan dimulai berdasarkan [phoityne-vscode-0.0.28.0](https://hackage.haskell.org/package/phoityne-vscode).  
Nama paket diubah (karena nama "phoityne-vscode" bersifat ambigu), dan dilakukan beberapa refaktor.

* Haskell Debugger
  * haskell-debug-adapter  
    Pustaka ini.
  * [haskell-dap](https://github.com/phoityne/haskell-dap)  
    Implementasi Haskell untuk data antarmuka DAP.
  * [ghci-dap](https://github.com/phoityne/ghci-dap)  
    GHCi yang memiliki antarmuka DAP.

* Klien debug adapter
  * [phoityne-vscode](https://marketplace.visualstudio.com/items?itemName=phoityne.phoityne-vscode)([hdx4vsc](https://github.com/phoityne/hdx4vsc))  
    Ekstensi untuk VSCode.
  * [hdx4vim](https://github.com/phoityne/hdx4vim)  
    Ini hanyalah konfigurasi untuk [vimspector](https://github.com/puremourning/vimspector), yaitu klien debug adapter untuk Vim.   
  Lihat contoh konfigurasi.
  * [hdx4emacs](https://github.com/phoityne/hdx4emacs)  
    Ini hanyalah konfigurasi untuk dap-mode di Emacs.  
    Lihat contoh konfigurasi.
  * [hdx4vs](https://github.com/phoityne/hdx4vs)  
    Ekstensi untuk Visual Studio.
