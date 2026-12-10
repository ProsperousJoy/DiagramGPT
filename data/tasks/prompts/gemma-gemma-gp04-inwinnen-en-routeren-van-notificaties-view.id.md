Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 5 elemen dan 9 hubungan.
Judul: GP04 Inwinnen en routeren van notificaties view

Elemen:
E1. ApplicationComponent "Basisregistraties en landelijke voorzieningen"
E2. ApplicationComponent "Notificatierouteringcomponent"
E3. ApplicationComponent "Sectoraal knooppunt"
E4. ApplicationComponent "Specifiek zaakafhandelcomponent"
E5. ApplicationComponent "Verwerkingenloggingcomponent"

Hubungan:
R1. Flow dari E2 ke E4 "routeren notificatie naar afnemer"
R2. Flow dari E2 ke E5 "logging van ontvangst en afhandeling notificatie"
R3. Flow dari E1 ke E2 "leveren notificatie"
R4. Flow dari E4 ke E2 "leveren notificatie"
R5. Flow dari E4 ke E5 "loggen verzending notificatie"
R6. Flow dari E4 ke E2 "instellen abonnementen"
R7. Flow dari E4 ke E2 "aanmelden als afnemer"
R8. Flow dari E4 ke E5 "logging van ontvangst en afhandeling notificatie"
R9. Flow dari E3 ke E2 "leveren notificatie"
