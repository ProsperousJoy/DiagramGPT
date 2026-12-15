Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 6 elements and 5 relationships.
Title: ZGW10 Notificeren over zaken

Elements:
E1. ApplicationComponent "Relatiebeheercomponent (CRM)"
E2. ApplicationComponent "Zaakafhandelcomponent"
E3. ApplicationComponent "Outputmanagementcomponent"
E4. ApplicationComponent "Notificatierouteringcomponent"
E5. ApplicationComponent "Zaakregistratiecomponent"
E6. ApplicationComponent "Documentregistratiecomponent"

Relationships:
R1. Flow from E5 to E4 "1. Notificatie nieuwe of bijgewerkte zaak"
R2. Flow from E6 to E4 "2. Notificatie nieuw of gewijzigd document"
R3. Flow from E4 to E3 "3c. notificeren over zaak"
R4. Flow from E4 to E2 "3b. notificeren over zaak"
R5. Flow from E4 to E1 "3a.notificeren over zaak"
