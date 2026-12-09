Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 4 elemen dan 2 hubungan.
Judul: 01 Mutable Server

Elemen:
E1. Node "Server (Ubuntu, RedHat, etc)"
E2. ApplicationComponent "Server" (di dalam E1)
E3. DataObject "DB" (di dalam E1)
E4. DataObject "FS" (di dalam E1)

Hubungan:
R1. Access dengan accessType=Write dari E2 ke E3
R2. Access dengan accessType=Write dari E2 ke E4
