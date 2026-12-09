Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 17 elements and 13 relationships.
Title: SWC beheerview OB

Elements:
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
E11. ApplicationService "Ondersteunen omgevingsstrategie" (inside E9)
E12. ApplicationService "Ondersteunen omgevingsbeleid" (inside E9)
E13. ApplicationService "Ondersteunen besluitvorming omgevingsdocumenten" (inside E10)
E14. ApplicationInterface "Geo-validatieservice API"
E15. ApplicationInterface "OW-validatieservice API"
E16. Constraint "Geo-validatieservice API-standaard"
E17. Constraint "OW-validateservice API-standaard"

Relationships:
R1. Realization from E6 to E3 "Verplicht"
R2. Realization from E6 to E2 "Verplicht"
R3. Serving from E6 to E9 "Verplicht"
R4. Realization from E6 to E1 "Verplicht"
R5. Realization from E8 to E5 "Aanbevolen"
R6. Realization from E7 to E4 "Aanbevolen"
R7. Serving from E7 to E9 "Aanbevolen"
R8. Composition from E9 to E8 "Aanbevolen"
R9. Aggregation from E9 to E10
R10. Realization from E14 to E16
R11. Serving from E14 to E9 "Aanbevolen"
R12. Realization from E15 to E17
R13. Serving from E15 to E9 "Aanbevolen"
