Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 6 elemen dan 6 hubungan.
Judul: Documentbeheer- en registratiecomponent interfaces

Elemen:
E1. ApplicationComponent "Documentbeheercomponent"
E2. ApplicationInterface "Documenten API"
E3. ApplicationInterface "Notificaties API (ontvangen)"
E4. ApplicationComponent "Documentregistratiecomponent"
E5. ApplicationInterface "Notificaties API (aanbieden, routeren, abonneren)"
E6. ApplicationInterface "Autorisaties API"

Hubungan:
R1. Composition dari E4 ke E2 "Verplicht"
R2. Serving dari E6 ke E1 "Aanbevolen"
R3. Serving dari E6 ke E4 "Aanbevolen"
R4. Serving dari E2 ke E1 "Verplicht"
R5. Serving dari E5 ke E4 "Aanbevolen"
R6. Serving dari E3 ke E1 "Aanbevolen"
