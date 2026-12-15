Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 3 elemen dan 4 hubungan.
Judul: ZGW04 inzien en bijwerken zaak door KCC

Elemen:
E1. ApplicationComponent "Relatiebeheercomponent (CRM)"
E2. ApplicationComponent "Zaakregistratiecomponent"
E3. ApplicationComponent "Documentregistratiecomponent"

Hubungan:
R1. Flow dari E2 ke E1 "1. inzien zaakgegevens"
R2. Flow dari E3 ke E1 "3. inzien zaakdocumenten"
R3. Flow dari E1 ke E3 "4. bijwerken zaakdocumenten"
R4. Flow dari E1 ke E2 "2. bijwerken zaakgegevens"
