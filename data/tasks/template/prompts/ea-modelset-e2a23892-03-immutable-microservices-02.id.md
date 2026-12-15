Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 6 elemen dan 4 hubungan.
Judul: 03 Immutable Microservices 02

Elemen:
E1. Node "Server (Ubuntu, RedHat, etc)"
E2. ApplicationService "Reverse Proxy" (di dalam E1)
E3. ApplicationComponent "Microservice 01" (di dalam E1)
E4. ApplicationComponent "Microservice 02" (di dalam E1)
E5. DataObject "DB" (di dalam E1)
E6. DataObject "FS" (di dalam E1)

Hubungan:
R1. Serving dari E2 ke E3
R2. Serving dari E2 ke E4
R3. Access dengan accessType=Write dari E3 ke E5
R4. Access dengan accessType=Write dari E4 ke E6
