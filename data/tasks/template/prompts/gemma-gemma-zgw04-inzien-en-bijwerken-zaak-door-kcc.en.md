Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 3 elements and 4 relationships.
Title: ZGW04 inzien en bijwerken zaak door KCC

Elements:
E1. ApplicationComponent "Relatiebeheercomponent (CRM)"
E2. ApplicationComponent "Zaakregistratiecomponent"
E3. ApplicationComponent "Documentregistratiecomponent"

Relationships:
R1. Flow from E2 to E1 "1. inzien zaakgegevens"
R2. Flow from E3 to E1 "3. inzien zaakdocumenten"
R3. Flow from E1 to E3 "4. bijwerken zaakdocumenten"
R4. Flow from E1 to E2 "2. bijwerken zaakgegevens"
