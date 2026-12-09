Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 7 elemen dan 6 hubungan.
Judul: Besluiten API

Elemen:
E1. ApplicationComponent "Relatiebeheercomponent (CRM)"
E2. ApplicationComponent "Mijngemeentecomponent"
E3. ApplicationComponent "Zaakafhandelcomponent"
E4. ApplicationInterface "Besluiten API"
E5. Constraint "Besluiten API-standaard"
E6. ApplicationComponent "Zaakregistratiecomponent"
E7. ApplicationService "Zaakgericht werken"

Hubungan:
R1. Assignment dari E4 ke E7
R2. Serving dari E4 ke E1 "Verplicht"
R3. Serving dari E4 ke E3 "Verplicht"
R4. Serving dari E4 ke E2 "Verplicht"
R5. Realization dari E4 ke E5
R6. Composition dari E6 ke E4 "Verplicht"
