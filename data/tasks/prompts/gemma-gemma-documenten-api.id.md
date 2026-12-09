Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 8 hubungan.
Judul: Documenten API

Elemen:
E1. ApplicationComponent "E-formulieren publicatie-en-beheercomponent"
E2. ApplicationComponent "Mijngemeentecomponent"
E3. ApplicationComponent "Relatiebeheercomponent (CRM)"
E4. ApplicationComponent "Documentbeheercomponent"
E5. ApplicationComponent "Zaakafhandelcomponent"
E6. ApplicationInterface "Documenten API"
E7. Constraint "Documenten API-standaard"
E8. ApplicationComponent "Documentregistratiecomponent"
E9. ApplicationService "Zaakgericht werken"

Hubungan:
R1. Serving dari E6 ke E5 "Verplicht"
R2. Serving dari E6 ke E2 "Verplicht"
R3. Serving dari E6 ke E4 "Verplicht"
R4. Serving dari E6 ke E1 "Verplicht"
R5. Serving dari E6 ke E3 "Verplicht"
R6. Assignment dari E6 ke E9
R7. Realization dari E6 ke E7
R8. Composition dari E8 ke E6 "Verplicht"
