Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 9 hubungan.
Judul: Zaken API

Elemen:
E1. ApplicationComponent "Mijngemeentecomponent"
E2. ApplicationComponent "Relatiebeheercomponent (CRM)"
E3. ApplicationComponent "E-formulieren publicatie-en-beheercomponent"
E4. ApplicationComponent "Zaakafhandelcomponent"
E5. ApplicationInterface "Zaken API"
E6. Constraint "Zaken API-standaard"
E7. ApplicationComponent "Zaakregistratiecomponent"
E8. ApplicationService "Zaakgericht werken"

Hubungan:
R1. Assignment dari E5 ke E8
R2. Serving dari E5 ke E2 "Verplicht"
R3. Serving dari E5 ke E4 "Verplicht"
R4. Serving dari E5 ke E1 "Verplicht"
R5. Serving dari E5 ke E3 "Verplicht"
R6. Realization dari E5 ke E6
R7. Realization dari E2 ke E6 "Verplicht"
R8. Composition dari E7 ke E5 "Verplicht"
R9. Realization dari E7 ke E6 "Verplicht"
