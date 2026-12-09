Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 9 relationships.
Title: Zaken API

Elements:
E1. ApplicationComponent "Mijngemeentecomponent"
E2. ApplicationComponent "Relatiebeheercomponent (CRM)"
E3. ApplicationComponent "E-formulieren publicatie-en-beheercomponent"
E4. ApplicationComponent "Zaakafhandelcomponent"
E5. ApplicationInterface "Zaken API"
E6. Constraint "Zaken API-standaard"
E7. ApplicationComponent "Zaakregistratiecomponent"
E8. ApplicationService "Zaakgericht werken"

Relationships:
R1. Assignment from E5 to E8
R2. Serving from E5 to E2 "Verplicht"
R3. Serving from E5 to E4 "Verplicht"
R4. Serving from E5 to E1 "Verplicht"
R5. Serving from E5 to E3 "Verplicht"
R6. Realization from E5 to E6
R7. Realization from E2 to E6 "Verplicht"
R8. Composition from E7 to E5 "Verplicht"
R9. Realization from E7 to E6 "Verplicht"
