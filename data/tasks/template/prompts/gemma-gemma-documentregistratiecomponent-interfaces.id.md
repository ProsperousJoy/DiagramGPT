Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 6 hubungan.
Judul: Documentregistratiecomponent interfaces

Elemen:
E1. Container "Realisatie-relaties voor SWC. Overbodig zodra de GEMMA wiki import deze kan afleiden uit de interface relaties."
E2. ApplicationInterface "Documenten API"
E3. Constraint "Documenten API-standaard" (di dalam E1)
E4. ApplicationComponent "Documentregistratiecomponent"
E5. ApplicationInterface "Autorisaties API"
E6. ApplicationInterface "Notificaties API (aanbieden, routeren, abonneren)"
E7. Constraint "Autorisaties API-standaard" (di dalam E1)
E8. Constraint "Notificaties API-standaard (aanbieden, routeren, abonneren)" (di dalam E1)

Hubungan:
R1. Realization dari E4 ke E8 "Aanbevolen"
R2. Realization dari E4 ke E3 "Verplicht"
R3. Realization dari E4 ke E7 "Aanbevolen"
R4. Composition dari E4 ke E2 "Verplicht"
R5. Serving dari E5 ke E4 "Aanbevolen"
R6. Serving dari E6 ke E4 "Aanbevolen"
