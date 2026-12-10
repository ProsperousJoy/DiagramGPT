Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 5 elements and 9 relationships.
Title: GP04 Inwinnen en routeren van notificaties view

Elements:
E1. ApplicationComponent "Basisregistraties en landelijke voorzieningen"
E2. ApplicationComponent "Notificatierouteringcomponent"
E3. ApplicationComponent "Sectoraal knooppunt"
E4. ApplicationComponent "Specifiek zaakafhandelcomponent"
E5. ApplicationComponent "Verwerkingenloggingcomponent"

Relationships:
R1. Flow from E2 to E4 "routeren notificatie naar afnemer"
R2. Flow from E2 to E5 "logging van ontvangst en afhandeling notificatie"
R3. Flow from E1 to E2 "leveren notificatie"
R4. Flow from E4 to E2 "leveren notificatie"
R5. Flow from E4 to E5 "loggen verzending notificatie"
R6. Flow from E4 to E2 "instellen abonnementen"
R7. Flow from E4 to E2 "aanmelden als afnemer"
R8. Flow from E4 to E5 "logging van ontvangst en afhandeling notificatie"
R9. Flow from E3 to E2 "leveren notificatie"
