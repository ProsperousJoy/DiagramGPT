Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 10 hubungan.
Judul: Mijngemeentecomponent interfaces

Elemen:
E1. Container "Realisatie-relaties voor SWC. Overbodig zodra de GEMMA wiki import deze kan afleiden uit de interface relaties."
E2. ApplicationComponent "Mijngemeentecomponent"
E3. ApplicationInterface "Documenten API"
E4. ApplicationInterface "Zaken API"
E5. ApplicationInterface "Autorisaties API"
E6. Constraint "Documenten API-standaard" (di dalam E1)
E7. Constraint "Zaken API-standaard" (di dalam E1)
E8. Constraint "Autorisaties API-standaard" (di dalam E1)
E9. Constraint "Besluiten API-standaard" (di dalam E1)
E10. Constraint "Notificaties API-standaard (ontvangen)" (di dalam E1)
E11. ApplicationInterface "Besluiten API"
E12. ApplicationInterface "Notificaties API (ontvangen)"

Hubungan:
R1. Realization dari E2 ke E9 "Verplicht"
R2. Realization dari E2 ke E6 "Verplicht"
R3. Realization dari E2 ke E7 "Verplicht"
R4. Realization dari E2 ke E8 "Aanbevolen"
R5. Realization dari E2 ke E10 "Aanbevolen"
R6. Serving dari E11 ke E2 "Verplicht"
R7. Serving dari E12 ke E2 "Aanbevolen"
R8. Serving dari E5 ke E2 "Aanbevolen"
R9. Serving dari E3 ke E2 "Verplicht"
R10. Serving dari E4 ke E2 "Verplicht"
