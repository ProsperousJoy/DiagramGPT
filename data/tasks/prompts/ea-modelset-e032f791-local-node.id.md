Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 6 elemen dan 3 hubungan.
Judul: Local Node

Elemen:
E1. ApplicationComponent "Curl"
E2. BusinessActor "User"
E3. Device "PC"
E4. Node "Local Node" (di dalam E3)
E5. TechnologyInterface "Local RPC" (di dalam E4)
E6. Node "Node"

Hubungan:
R1. Serving dari E3 ke E2
R2. Association dari E4 ke E6 "Port: 30303"
R3. Association dari E5 ke E1
