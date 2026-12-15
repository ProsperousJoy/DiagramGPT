Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 6 hubungan.
Judul: Local node and MetaMask

Elemen:
E1. ApplicationComponent "Browser"
E2. ApplicationFunction "Metamask"
E3. ApplicationFunction "web3.js library"
E4. BusinessActor "User"
E5. Device "PC"
E6. Node "Local Node" (di dalam E5)
E7. TechnologyInterface "Local RPC" (di dalam E6)
E8. Node "Node"

Hubungan:
R1. Association dari E5 ke E1
R2. Serving dari E5 ke E4
R3. Association dari E6 ke E8 "Port: 30303"
R4. Serving dari E7 ke E3 "JSON-RPC Port: 8545"
R5. Assignment dari E1 ke E2
R6. Serving dari E2 ke E3
