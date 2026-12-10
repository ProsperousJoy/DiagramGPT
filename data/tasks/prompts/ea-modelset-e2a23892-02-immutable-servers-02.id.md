Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 5 elemen dan 3 hubungan.
Judul: 02 Immutable Servers 02

Elemen:
E1. Node "Server (Ubuntu, RedHat, etc)"
E2. ApplicationService "Reverse Proxy" (di dalam E1)
E3. ApplicationComponent "Server" (di dalam E1)
E4. DataObject "DB" (di dalam E1)
E5. DataObject "FS" (di dalam E1)

Hubungan:
R1. Access dengan accessType=Write dari E3 ke E4
R2. Access dengan accessType=Write dari E3 ke E5
R3. Serving dari E2 ke E3
