Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 10 hubungan.
Judul: Salesforce Application Landscape Modelling Pattern

Elemen:
E1. Label (tanpa label)
E2. Label (tanpa label)
E3. Capability "Business Capability 1"
E4. Capability "Business Capability 2"
E5. Location "Market 1"
E6. ApplicationComponent "Sales Connect"
E7. ApplicationComponent "Service Connect"
E8. ApplicationComponent "SF App1" (di dalam E7)
E9. Location "Market 2"
E10. ApplicationComponent "SF App2" (di dalam E7)
E11. Node "SF-Org-Americas"
E12. Node "SF-Org-Europe"

Hubungan:
R1. Serving dari E11 ke E6
R2. Serving dari E11 ke E7
R3. Serving dari E12 ke E7
R4. Serving dari E6 ke E9
R5. Serving dari E7 ke E9
R6. Serving dari E8 ke E9
R7. Serving dari E8 ke E5
R8. Realization dari E8 ke E3
R9. Serving dari E10 ke E9
R10. Realization dari E10 ke E4
