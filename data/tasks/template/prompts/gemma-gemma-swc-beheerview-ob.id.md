Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 17 elemen dan 13 hubungan.
Judul: SWC beheerview OB

Elemen:
E1. Constraint "TPOD Omgevingsplan"
E2. Constraint "Omgevingsdocument aanbieden ebMS-standaard"
E3. Constraint "STOP - Officiele Publicaties"
E4. Constraint "Catalogus opvragen API-standaard"
E5. Constraint "Regels bij activiteiten API-standaard"
E6. ApplicationInterface "Omgevingsdocument aanbieden ebMS"
E7. ApplicationInterface "Catalogus opvragen API"
E8. ApplicationInterface "Regels bij activiteiten API"
E9. ApplicationComponent "Omgevingsbeleidcomponent"
E10. ApplicationComponent "Omgevingsdocumentviewercomponent"
E11. ApplicationService "Ondersteunen omgevingsstrategie" (di dalam E9)
E12. ApplicationService "Ondersteunen omgevingsbeleid" (di dalam E9)
E13. ApplicationService "Ondersteunen besluitvorming omgevingsdocumenten" (di dalam E10)
E14. ApplicationInterface "Geo-validatieservice API"
E15. ApplicationInterface "OW-validatieservice API"
E16. Constraint "Geo-validatieservice API-standaard"
E17. Constraint "OW-validateservice API-standaard"

Hubungan:
R1. Realization dari E6 ke E3 "Verplicht"
R2. Realization dari E6 ke E2 "Verplicht"
R3. Serving dari E6 ke E9 "Verplicht"
R4. Realization dari E6 ke E1 "Verplicht"
R5. Realization dari E8 ke E5 "Aanbevolen"
R6. Realization dari E7 ke E4 "Aanbevolen"
R7. Serving dari E7 ke E9 "Aanbevolen"
R8. Composition dari E9 ke E8 "Aanbevolen"
R9. Aggregation dari E9 ke E10
R10. Realization dari E14 ke E16
R11. Serving dari E14 ke E9 "Aanbevolen"
R12. Realization dari E15 ke E17
R13. Serving dari E15 ke E9 "Aanbevolen"
