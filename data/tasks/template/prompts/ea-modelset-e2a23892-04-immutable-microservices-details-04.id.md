Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 8 hubungan.
Judul: 04 Immutable Microservices Details 04

Elemen:
E1. Node "CoreOS"
E2. ApplicationService "Reverse Proxy" (di dalam E1)
E3. ApplicationComponent "Docker 01" (di dalam E1)
E4. ApplicationComponent "Docker 03" (di dalam E1)
E5. ApplicationComponent "Docker 02" (di dalam E1)
E6. DataObject "DB" (di dalam E1)
E7. DataObject "FS" (di dalam E1)
E8. ApplicationService "SystemD" (di dalam E1)
E9. DataObject "ETCD" (di dalam E1)
E10. ApplicationService "ConfigD" (di dalam E1)

Hubungan:
R1. Access dengan accessType=Write dari E10 ke E9
R2. Flow dari E10 ke E2
R3. Access dengan accessType=Write dari E8 ke E9
R4. Serving dari E8 ke E4
R5. Access dengan accessType=Write dari E3 ke E6
R6. Access dengan accessType=Write dari E5 ke E7
R7. Access dengan accessType=Write dari E4 ke E6
R8. Access dengan accessType=Write dari E4 ke E7
