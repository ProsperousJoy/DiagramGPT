Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 15 hubungan.
Judul: Notificaties API

Elemen:
E1. ApplicationComponent "E-formulieren publicatie-en-beheercomponent"
E2. ApplicationComponent "Zaakregistratiecomponent"
E3. ApplicationComponent "Documentbeheercomponent"
E4. ApplicationComponent "Documentregistratiecomponent"
E5. ApplicationComponent "Zaaktypecataloguscomponent"
E6. ApplicationComponent "Mijngemeentecomponent"
E7. ApplicationComponent "Zaakafhandelcomponent"
E8. ApplicationInterface "Notificaties API (aanbieden, routeren, abonneren)"
E9. Constraint "Notificaties API-standaard (aanbieden, routeren, abonneren)"
E10. ApplicationInterface "Notificaties API (ontvangen)"
E11. Constraint "Notificaties API-standaard (ontvangen)"
E12. ApplicationComponent "Notificatierouteringcomponent"
E13. ApplicationService "Notificering"
E14. ApplicationService "Zaakgericht werken"

Hubungan:
R1. Serving dari E8 ke E2 "Aanbevolen"
R2. Serving dari E8 ke E5 "Aanbevolen"
R3. Serving dari E8 ke E1 "Aanbevolen"
R4. Serving dari E8 ke E4 "Aanbevolen"
R5. Assignment dari E8 ke E13
R6. Assignment dari E8 ke E14
R7. Realization dari E8 ke E9
R8. Composition dari E12 ke E8 "Verplicht"
R9. Composition dari E12 ke E10 "Verplicht"
R10. Assignment dari E10 ke E13
R11. Serving dari E10 ke E3 "Aanbevolen"
R12. Serving dari E10 ke E6 "Aanbevolen"
R13. Serving dari E10 ke E7 "Aanbevolen"
R14. Assignment dari E10 ke E14
R15. Realization dari E10 ke E11
