Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 6 hubungan.
Judul: IoT Device Services

Elemen:
E1. Equipment "IoT Device"
E2. Grouping "Communication"
E3. TechnologyService "Device Registration Service" (di dalam E2)
E4. Node "Data Acquisition Gateway"
E5. TechnologyFunction "Data Acquisition" (di dalam E4)
E6. TechnologyService "Device Operation Service" (di dalam E2)
E7. TechnologyInterface "REST API"
E8. SystemSoftware "Container" (di dalam E4)
E9. TechnologyService "Notification Service" (di dalam E2)
E10. TechnologyService "PaaS Services"

Hubungan:
R1. Serving dari E2 ke E1
R2. Composition dari E4 ke E7
R3. Assignment dari E8 ke E5
R4. Realization dari E5 ke E2
R5. Assignment dari E7 ke E2
R6. Serving dari E10 ke E4
