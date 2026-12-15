Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 7 elemen dan 6 hubungan.
Judul: Template externe API-standaard

Elemen:
E1. ApplicationComponent "Monumentencomponent"
E2. ApplicationComponent "Inkomenscomponent"
E3. Grouping "Eindproduct"
E4. ApplicationInterface "BRK bevragen API"
E5. Constraint "BRK bevragen API-standaard"
E6. Constraint "BRK bevragen API-standaard (actueel)"
E7. ApplicationComponent "BRK - Basisregistratie Kadaster"

Hubungan:
R1. Realization dari E4 ke E5
R2. Serving dari E4 ke E1 "Aanbevolen"
R3. Serving dari E4 ke E2 "Aanbevolen"
R4. Composition dari E7 ke E4
R5. Specialization dari E6 ke E5
R6. Aggregation dari E3 ke E5
