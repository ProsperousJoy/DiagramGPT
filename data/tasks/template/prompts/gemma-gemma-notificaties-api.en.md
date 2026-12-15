Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 15 relationships.
Title: Notificaties API

Elements:
E1. ApplicationComponent "E-formulieren publicatie-en-beheercomponent"
E2. ApplicationComponent "Zaakregistratiecomponent"
E3. ApplicationComponent "Documentbeheercomponent"
E4. ApplicationComponent "Documentregistratiecomponent"
E5. ApplicationComponent "Zaaktypecataloguscomponent"
E6. ApplicationComponent "Mijngemeentecomponent"
E7. ApplicationComponent "Zaakafhandelcomponent"
E8. ApplicationInterface "Notificaties API (aanbieden, routeren, abonneren)"
E9. Constraint "Notificaties API-standaard (aanbieden, routeren, abonneren)"
E10. ApplicationInterface "Notificaties API (ontvangen)"
E11. Constraint "Notificaties API-standaard (ontvangen)"
E12. ApplicationComponent "Notificatierouteringcomponent"
E13. ApplicationService "Notificering"
E14. ApplicationService "Zaakgericht werken"

Relationships:
R1. Serving from E8 to E2 "Aanbevolen"
R2. Serving from E8 to E5 "Aanbevolen"
R3. Serving from E8 to E1 "Aanbevolen"
R4. Serving from E8 to E4 "Aanbevolen"
R5. Assignment from E8 to E13
R6. Assignment from E8 to E14
R7. Realization from E8 to E9
R8. Composition from E12 to E8 "Verplicht"
R9. Composition from E12 to E10 "Verplicht"
R10. Assignment from E10 to E13
R11. Serving from E10 to E3 "Aanbevolen"
R12. Serving from E10 to E6 "Aanbevolen"
R13. Serving from E10 to E7 "Aanbevolen"
R14. Assignment from E10 to E14
R15. Realization from E10 to E11
