Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 8 hubungan.
Judul: Zaaktypecataloguscomponent interfaces

Elemen:
E1. Container "Realisatie-relaties voor SWC. Overbodig zodra de GEMMA wiki import deze kan afleiden uit de interface relaties."
E2. Constraint "Catalogi API-standaard" (di dalam E1)
E3. ApplicationInterface "Catalogi API"
E4. ApplicationComponent "Zaaktypecataloguscomponent"
E5. Constraint "Autorisaties API-standaard" (di dalam E1)
E6. Constraint "Notificaties API-standaard (aanbieden, routeren, abonneren)" (di dalam E1)
E7. ApplicationInterface "Autorisaties API"
E8. ApplicationInterface "Notificaties API (aanbieden, routeren, abonneren)"
E9. Constraint "Referentielijsten en Selectielijst API-standaard" (di dalam E1)
E10. ApplicationInterface "Referentielijsten en Selectielijst API"

Hubungan:
R1. Realization dari E4 ke E6 "Aanbevolen"
R2. Realization dari E4 ke E5 "Aanbevolen"
R3. Realization dari E4 ke E2 "Verplicht"
R4. Composition dari E4 ke E3 "Verplicht"
R5. Realization dari E4 ke E9 "Verplicht"
R6. Serving dari E7 ke E4 "Aanbevolen"
R7. Serving dari E8 ke E4 "Aanbevolen"
R8. Serving dari E10 ke E4 "Verplicht"
