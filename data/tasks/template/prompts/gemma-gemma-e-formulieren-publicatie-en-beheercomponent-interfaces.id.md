Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 10 hubungan.
Judul: E-formulieren publicatie- en beheercomponent interfaces

Elemen:
E1. Container "Realisatie-relaties voor SWC. Overbodig zodra de GEMMA wiki import deze kan afleiden uit de interface relaties."
E2. ApplicationComponent "E-formulieren publicatie-en-beheercomponent"
E3. Constraint "Documenten API-standaard" (di dalam E1)
E4. Constraint "Zaken API-standaard" (di dalam E1)
E5. Constraint "Autorisaties API-standaard" (di dalam E1)
E6. ApplicationInterface "Documenten API"
E7. ApplicationInterface "Zaken API"
E8. ApplicationInterface "Autorisaties API"
E9. Constraint "Notificaties API-standaard (aanbieden, routeren, abonneren)" (di dalam E1)
E10. Constraint "Catalogi API-standaard" (di dalam E1)
E11. ApplicationInterface "Notificaties API (aanbieden, routeren, abonneren)"
E12. ApplicationInterface "Catalogi API"

Hubungan:
R1. Realization dari E2 ke E5 "Aanbevolen"
R2. Realization dari E2 ke E4 "Verplicht"
R3. Realization dari E2 ke E10 "Verplicht"
R4. Realization dari E2 ke E9 "Aanbevolen"
R5. Realization dari E2 ke E3 "Verplicht"
R6. Serving dari E8 ke E2 "Aanbevolen"
R7. Serving dari E11 ke E2 "Aanbevolen"
R8. Serving dari E6 ke E2 "Verplicht"
R9. Serving dari E7 ke E2 "Verplicht"
R10. Serving dari E12 ke E2 "Verplicht"
