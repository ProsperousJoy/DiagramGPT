Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 6 relationships.
Title: Besluiten API

Elements:
E1. ApplicationComponent "Relatiebeheercomponent (CRM)"
E2. ApplicationComponent "Mijngemeentecomponent"
E3. ApplicationComponent "Zaakafhandelcomponent"
E4. ApplicationInterface "Besluiten API"
E5. Constraint "Besluiten API-standaard"
E6. ApplicationComponent "Zaakregistratiecomponent"
E7. ApplicationService "Zaakgericht werken"

Relationships:
R1. Assignment from E4 to E7
R2. Serving from E4 to E1 "Verplicht"
R3. Serving from E4 to E3 "Verplicht"
R4. Serving from E4 to E2 "Verplicht"
R5. Realization from E4 to E5
R6. Composition from E6 to E4 "Verplicht"
