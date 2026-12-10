Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 7 elemen dan 6 hubungan.
Judul: Template interne API-standaard

Elemen:
E1. ApplicationComponent "Mijngemeentecomponent"
E2. ApplicationComponent "Documentbeheercomponent"
E3. Grouping "Eindproduct"
E4. ApplicationInterface "Documenten API"
E5. Constraint "Documenten API-standaard"
E6. Constraint "Documenten API-standaard v1.x"
E7. ApplicationComponent "Documentregistratiecomponent"

Hubungan:
R1. Serving dari E4 ke E2 "Verplicht"
R2. Realization dari E4 ke E5
R3. Serving dari E4 ke E1 "Verplicht"
R4. Specialization dari E6 ke E5
R5. Aggregation dari E3 ke E5
R6. Composition dari E7 ke E4 "Verplicht"
