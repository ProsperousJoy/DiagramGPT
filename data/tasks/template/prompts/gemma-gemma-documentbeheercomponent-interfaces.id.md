Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 6 hubungan.
Judul: Documentbeheercomponent interfaces

Elemen:
E1. Container "Realisatie-relaties voor SWC. Overbodig zodra de GEMMA wiki import deze kan afleiden uit de interface relaties."
E2. ApplicationComponent "Documentbeheercomponent"
E3. Constraint "Documenten API-standaard" (di dalam E1)
E4. Constraint "Autorisaties API-standaard" (di dalam E1)
E5. ApplicationInterface "Documenten API"
E6. ApplicationInterface "Notificaties API (ontvangen)"
E7. Constraint "Notificaties API-standaard (ontvangen)" (di dalam E1)
E8. ApplicationInterface "Autorisaties API"

Hubungan:
R1. Realization dari E2 ke E3 "Verplicht"
R2. Realization dari E2 ke E7 "Aanbevolen"
R3. Realization dari E2 ke E4 "Aanbevolen"
R4. Serving dari E8 ke E2 "Aanbevolen"
R5. Serving dari E5 ke E2 "Verplicht"
R6. Serving dari E6 ke E2 "Aanbevolen"
