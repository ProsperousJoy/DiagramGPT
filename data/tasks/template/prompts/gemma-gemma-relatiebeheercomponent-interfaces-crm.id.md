Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 8 hubungan.
Judul: Relatiebeheercomponent interfaces (CRM)

Elemen:
E1. Container "Realisatie-relaties voor SWC. Overbodig zodra de GEMMA wiki import deze kan afleiden uit de interface relaties."
E2. ApplicationComponent "Relatiebeheercomponent (CRM)"
E3. Constraint "Zaken API-standaard" (di dalam E1)
E4. Constraint "Documenten API-standaard" (di dalam E1)
E5. ApplicationInterface "Zaken API"
E6. ApplicationInterface "Documenten API"
E7. Constraint "Besluiten API-standaard" (di dalam E1)
E8. Constraint "Autorisaties API-standaard" (di dalam E1)
E9. ApplicationInterface "Besluiten API"
E10. ApplicationInterface "Autorisaties API"

Hubungan:
R1. Realization dari E2 ke E7 "Verplicht"
R2. Realization dari E2 ke E4 "Verplicht"
R3. Realization dari E2 ke E8 "Aanbevolen"
R4. Realization dari E2 ke E3 "Verplicht"
R5. Serving dari E10 ke E2 "Aanbevolen"
R6. Serving dari E9 ke E2 "Verplicht"
R7. Serving dari E6 ke E2 "Verplicht"
R8. Serving dari E5 ke E2 "Verplicht"
