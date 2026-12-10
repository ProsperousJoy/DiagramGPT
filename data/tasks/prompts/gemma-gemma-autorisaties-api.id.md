Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 12 hubungan.
Judul: Autorisaties API

Elemen:
E1. ApplicationComponent "Zaakregistratiecomponent"
E2. ApplicationComponent "Zaaktypecataloguscomponent"
E3. ApplicationComponent "Documentregistratiecomponent"
E4. ApplicationComponent "Relatiebeheercomponent (CRM)"
E5. ApplicationComponent "Mijngemeentecomponent"
E6. ApplicationComponent "E-formulieren publicatie-en-beheercomponent"
E7. ApplicationComponent "Zaakafhandelcomponent"
E8. ApplicationComponent "Documentbeheercomponent"
E9. ApplicationComponent "Notificatierouteringcomponent"
E10. ApplicationInterface "Autorisaties API"
E11. Constraint "Autorisaties API-standaard"
E12. ApplicationService "Toegangsbeveiliging"
E13. ApplicationService "Zaakgericht werken"

Hubungan:
R1. Assignment dari E10 ke E12
R2. Serving dari E10 ke E8 "Aanbevolen"
R3. Serving dari E10 ke E1 "Aanbevolen"
R4. Serving dari E10 ke E2 "Aanbevolen"
R5. Serving dari E10 ke E3 "Aanbevolen"
R6. Serving dari E10 ke E4 "Aanbevolen"
R7. Serving dari E10 ke E9 "Aanbevolen"
R8. Serving dari E10 ke E5 "Aanbevolen"
R9. Serving dari E10 ke E7 "Aanbevolen"
R10. Serving dari E10 ke E6 "Aanbevolen"
R11. Assignment dari E10 ke E13
R12. Realization dari E10 ke E11
