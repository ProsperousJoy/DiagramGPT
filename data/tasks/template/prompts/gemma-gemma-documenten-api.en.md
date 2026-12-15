Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 8 relationships.
Title: Documenten API

Elements:
E1. ApplicationComponent "E-formulieren publicatie-en-beheercomponent"
E2. ApplicationComponent "Mijngemeentecomponent"
E3. ApplicationComponent "Relatiebeheercomponent (CRM)"
E4. ApplicationComponent "Documentbeheercomponent"
E5. ApplicationComponent "Zaakafhandelcomponent"
E6. ApplicationInterface "Documenten API"
E7. Constraint "Documenten API-standaard"
E8. ApplicationComponent "Documentregistratiecomponent"
E9. ApplicationService "Zaakgericht werken"

Relationships:
R1. Serving from E6 to E5 "Verplicht"
R2. Serving from E6 to E2 "Verplicht"
R3. Serving from E6 to E4 "Verplicht"
R4. Serving from E6 to E1 "Verplicht"
R5. Serving from E6 to E3 "Verplicht"
R6. Assignment from E6 to E9
R7. Realization from E6 to E7
R8. Composition from E8 to E6 "Verplicht"
