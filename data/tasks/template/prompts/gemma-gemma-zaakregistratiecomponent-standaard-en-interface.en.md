Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 13 relationships.
Title: Zaakregistratiecomponent standaard en interface

Elements:
E1. Container "GEMMA 2 - verplichte en aanbevolen standaarden"
E2. ApplicationComponent "E-formulieren publicatie-en-beheercomponent" (inside E1)
E3. ApplicationComponent "Mijngemeentecomponent" (inside E1)
E4. ApplicationComponent "Zaakafhandelcomponent" (inside E1)
E5. ApplicationComponent "Relatiebeheercomponent (CRM)" (inside E1)
E6. ApplicationService "Zaakgericht werken"
E7. Constraint "Zaken API-standaard" (inside E1)
E8. ApplicationInterface "Zaken API"
E9. ApplicationComponent "Zaakregistratiecomponent" (inside E1)

Relationships:
R1. Realization from E9 to E7 "Verplicht"
R2. Composition from E9 to E8 "Verplicht"
R3. Realization from E5 to E7 "Verplicht"
R4. Realization from E3 to E7 "Verplicht"
R5. Realization from E2 to E7 "Verplicht"
R6. Realization from E4 to E7 "Verplicht"
R7. Realization from E6 to E7
R8. Realization from E8 to E7
R9. Serving from E8 to E2 "Verplicht"
R10. Serving from E8 to E3 "Verplicht"
R11. Serving from E8 to E4 "Verplicht"
R12. Serving from E8 to E5 "Verplicht"
R13. Assignment from E8 to E6
