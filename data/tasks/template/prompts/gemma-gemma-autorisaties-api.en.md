Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 12 relationships.
Title: Autorisaties API

Elements:
E1. ApplicationComponent "Zaakregistratiecomponent"
E2. ApplicationComponent "Zaaktypecataloguscomponent"
E3. ApplicationComponent "Documentregistratiecomponent"
E4. ApplicationComponent "Relatiebeheercomponent (CRM)"
E5. ApplicationComponent "Mijngemeentecomponent"
E6. ApplicationComponent "E-formulieren publicatie-en-beheercomponent"
E7. ApplicationComponent "Zaakafhandelcomponent"
E8. ApplicationComponent "Documentbeheercomponent"
E9. ApplicationComponent "Notificatierouteringcomponent"
E10. ApplicationInterface "Autorisaties API"
E11. Constraint "Autorisaties API-standaard"
E12. ApplicationService "Toegangsbeveiliging"
E13. ApplicationService "Zaakgericht werken"

Relationships:
R1. Assignment from E10 to E12
R2. Serving from E10 to E8 "Aanbevolen"
R3. Serving from E10 to E1 "Aanbevolen"
R4. Serving from E10 to E2 "Aanbevolen"
R5. Serving from E10 to E3 "Aanbevolen"
R6. Serving from E10 to E4 "Aanbevolen"
R7. Serving from E10 to E9 "Aanbevolen"
R8. Serving from E10 to E5 "Aanbevolen"
R9. Serving from E10 to E7 "Aanbevolen"
R10. Serving from E10 to E6 "Aanbevolen"
R11. Assignment from E10 to E13
R12. Realization from E10 to E11
