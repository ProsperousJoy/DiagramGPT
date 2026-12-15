Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 6 hubungan.
Judul: 04 Immutable Microservices Details 03

Elemen:
E1. Node "CoreOS"
E2. ApplicationService "Reverse Proxy" (di dalam E1)
E3. ApplicationComponent "Docker 01" (di dalam E1)
E4. ApplicationComponent "Docker 02" (di dalam E1)
E5. DataObject "DB" (di dalam E1)
E6. DataObject "FS" (di dalam E1)
E7. ApplicationService "SystemD" (di dalam E1)
E8. DataObject "ETCD" (di dalam E1)
E9. ApplicationService "ConfigD" (di dalam E1)

Hubungan:
R1. Access dengan accessType=Write dari E9 ke E8
R2. Flow dari E9 ke E2
R3. Access dengan accessType=Write dari E7 ke E8
R4. Serving dari E7 ke E4
R5. Access dengan accessType=Write dari E3 ke E5
R6. Access dengan accessType=Write dari E4 ke E6
