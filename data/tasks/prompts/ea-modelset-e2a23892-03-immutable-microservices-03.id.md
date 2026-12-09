Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 7 elemen dan 7 hubungan.
Judul: 03 Immutable Microservices 03

Elemen:
E1. Node "Server (Ubuntu, RedHat, etc)"
E2. ApplicationService "Reverse Proxy" (di dalam E1)
E3. ApplicationComponent "Microservice 01" (di dalam E1)
E4. ApplicationComponent "Microservice 03" (di dalam E1)
E5. ApplicationComponent "Microservice 02" (di dalam E1)
E6. DataObject "DB" (di dalam E1)
E7. DataObject "FS" (di dalam E1)

Hubungan:
R1. Serving dari E2 ke E3
R2. Serving dari E2 ke E4
R3. Serving dari E2 ke E5
R4. Access dengan accessType=Write dari E3 ke E6
R5. Access dengan accessType=Write dari E5 ke E7
R6. Access dengan accessType=Write dari E4 ke E6
R7. Access dengan accessType=Write dari E4 ke E7
