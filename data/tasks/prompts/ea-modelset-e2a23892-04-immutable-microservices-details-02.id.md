Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 5 hubungan.
Judul: 04 Immutable Microservices Details 02

Elemen:
E1. Node "CoreOS"
E2. ApplicationService "Reverse Proxy" (di dalam E1)
E3. ApplicationComponent "Docker 01" (di dalam E1)
E4. DataObject "DB" (di dalam E1)
E5. DataObject "FS" (di dalam E1)
E6. ApplicationService "SystemD" (di dalam E1)
E7. DataObject "ETCD" (di dalam E1)
E8. ApplicationService "ConfigD" (di dalam E1)

Hubungan:
R1. Access dengan accessType=Write dari E8 ke E7
R2. Flow dari E8 ke E2
R3. Serving dari E6 ke E3
R4. Access dengan accessType=Write dari E6 ke E7
R5. Access dengan accessType=Write dari E3 ke E4
