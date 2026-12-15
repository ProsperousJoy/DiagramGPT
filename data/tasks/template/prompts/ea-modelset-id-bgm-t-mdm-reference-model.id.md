Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 7 hubungan.
Judul: MDM Reference model

Elemen:
E1. ApplicationComponent "Business Software 2 (e.g. CRM)"
E2. ApplicationComponent "Business Software 1 (e.g. ERP)"
E3. ApplicationComponent "Business Software 3 (e.g. proprietary)"
E4. ApplicationService "Data Synchronization"
E5. ApplicationComponent "Master Data Management Hub"
E6. DataObject "Shared Data 1" (di dalam E2)
E7. DataObject "Shared Data 2" (di dalam E5)
E8. DataObject "Shared Data 3" (di dalam E5)

Hubungan:
R1. Access dengan accessType=Write dari E5 ke E6
R2. Access dengan accessType=Write dari E5 ke E8
R3. Realization dari E5 ke E4
R4. Access dengan accessType=Write dari E5 ke E7
R5. Serving dari E4 ke E2
R6. Serving dari E4 ke E1
R7. Serving dari E4 ke E3
