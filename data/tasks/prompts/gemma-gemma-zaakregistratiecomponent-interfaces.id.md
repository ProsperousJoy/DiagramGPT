Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 10 hubungan.
Judul: Zaakregistratiecomponent interfaces

Elemen:
E1. Container "Realisatie-relaties voor SWC. Overbodig zodra de GEMMA wiki import deze kan afleiden uit de interface relaties."
E2. Constraint "Zaken API-standaard" (di dalam E1)
E3. Constraint "Besluiten API-standaard" (di dalam E1)
E4. ApplicationInterface "Zaken API"
E5. ApplicationInterface "Besluiten API"
E6. ApplicationComponent "Zaakregistratiecomponent"
E7. Constraint "Catalogi API-standaard" (di dalam E1)
E8. Constraint "Autorisaties API-standaard" (di dalam E1)
E9. ApplicationInterface "Catalogi API"
E10. ApplicationInterface "Notificaties API (aanbieden, routeren, abonneren)"
E11. Constraint "Notificaties API-standaard (aanbieden, routeren, abonneren)" (di dalam E1)
E12. ApplicationInterface "Autorisaties API"

Hubungan:
R1. Realization dari E6 ke E3 "Verplicht"
R2. Realization dari E6 ke E8 "Aanbevolen"
R3. Realization dari E6 ke E7 "Verplicht"
R4. Realization dari E6 ke E2 "Verplicht"
R5. Realization dari E6 ke E11 "Aanbevolen"
R6. Composition dari E6 ke E5 "Verplicht"
R7. Composition dari E6 ke E4 "Verplicht"
R8. Serving dari E9 ke E6 "Verplicht"
R9. Serving dari E12 ke E6 "Aanbevolen"
R10. Serving dari E10 ke E6 "Aanbevolen"
