Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 6 relationships.
Title: Template interne API-standaard

Elements:
E1. ApplicationComponent "Mijngemeentecomponent"
E2. ApplicationComponent "Documentbeheercomponent"
E3. Grouping "Eindproduct"
E4. ApplicationInterface "Documenten API"
E5. Constraint "Documenten API-standaard"
E6. Constraint "Documenten API-standaard v1.x"
E7. ApplicationComponent "Documentregistratiecomponent"

Relationships:
R1. Serving from E4 to E2 "Verplicht"
R2. Realization from E4 to E5
R3. Serving from E4 to E1 "Verplicht"
R4. Specialization from E6 to E5
R5. Aggregation from E3 to E5
R6. Composition from E7 to E4 "Verplicht"
