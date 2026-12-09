Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 6 relationships.
Title: Template externe API-standaard

Elements:
E1. ApplicationComponent "Monumentencomponent"
E2. ApplicationComponent "Inkomenscomponent"
E3. Grouping "Eindproduct"
E4. ApplicationInterface "BRK bevragen API"
E5. Constraint "BRK bevragen API-standaard"
E6. Constraint "BRK bevragen API-standaard (actueel)"
E7. ApplicationComponent "BRK - Basisregistratie Kadaster"

Relationships:
R1. Realization from E4 to E5
R2. Serving from E4 to E1 "Aanbevolen"
R3. Serving from E4 to E2 "Aanbevolen"
R4. Composition from E7 to E4
R5. Specialization from E6 to E5
R6. Aggregation from E3 to E5
