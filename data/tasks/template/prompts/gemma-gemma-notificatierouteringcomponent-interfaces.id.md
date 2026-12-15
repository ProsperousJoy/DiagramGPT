Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 6 hubungan.
Judul: Notificatierouteringcomponent interfaces

Elemen:
E1. Container "Realisatie-relaties voor SWC. Overbodig zodra de GEMMA wiki import deze kan afleiden uit de interface relaties."
E2. Constraint "Notificaties API-standaard (aanbieden, routeren, abonneren)" (di dalam E1)
E3. Constraint "Notificaties API-standaard (ontvangen)" (di dalam E1)
E4. ApplicationInterface "Notificaties API (aanbieden, routeren, abonneren)"
E5. ApplicationInterface "Notificaties API (ontvangen)"
E6. ApplicationComponent "Notificatierouteringcomponent"
E7. ApplicationInterface "Autorisaties API"
E8. Constraint "Autorisaties API-standaard" (di dalam E1)

Hubungan:
R1. Realization dari E6 ke E2 "Verplicht"
R2. Realization dari E6 ke E8 "Aanbevolen"
R3. Composition dari E6 ke E4 "Verplicht"
R4. Realization dari E6 ke E3 "Verplicht"
R5. Composition dari E6 ke E5 "Verplicht"
R6. Serving dari E7 ke E6 "Aanbevolen"
