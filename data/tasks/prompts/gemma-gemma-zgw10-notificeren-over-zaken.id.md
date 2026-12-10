Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 6 elemen dan 5 hubungan.
Judul: ZGW10 Notificeren over zaken

Elemen:
E1. ApplicationComponent "Relatiebeheercomponent (CRM)"
E2. ApplicationComponent "Zaakafhandelcomponent"
E3. ApplicationComponent "Outputmanagementcomponent"
E4. ApplicationComponent "Notificatierouteringcomponent"
E5. ApplicationComponent "Zaakregistratiecomponent"
E6. ApplicationComponent "Documentregistratiecomponent"

Hubungan:
R1. Flow dari E5 ke E4 "1. Notificatie nieuwe of bijgewerkte zaak"
R2. Flow dari E6 ke E4 "2. Notificatie nieuw of gewijzigd document"
R3. Flow dari E4 ke E3 "3c. notificeren over zaak"
R4. Flow dari E4 ke E2 "3b. notificeren over zaak"
R5. Flow dari E4 ke E1 "3a.notificeren over zaak"
