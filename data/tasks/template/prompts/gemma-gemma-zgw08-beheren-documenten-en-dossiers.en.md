Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 3 elements and 3 relationships.
Title: ZGW08 beheren documenten en dossiers

Elements:
E1. ApplicationComponent "Documentbeheercomponent"
E2. ApplicationComponent "Zaakregistratiecomponent"
E3. ApplicationComponent "Documentregistratiecomponent"

Relationships:
R1. Flow from E1 to E3 "2. bijwerken van (zaak)documenten"
R2. Flow from E3 to E1 "1. inzien van (zaak)documenten"
R3. Flow from E2 to E1 "3. inzien van zaken"
