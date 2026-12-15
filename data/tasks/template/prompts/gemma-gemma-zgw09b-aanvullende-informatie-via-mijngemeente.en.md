Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 4 elements and 3 relationships.
Title: ZGW09b Aanvullende informatie via Mijngemeente

Elements:
E1. ApplicationComponent "Mijngemeentecomponent"
E2. ApplicationComponent "Zaakafhandelcomponent"
E3. ApplicationComponent "Zaakregistratiecomponent"
E4. ApplicationComponent "Documentregistratiecomponent"

Relationships:
R1. Flow from E3 to E1 "1. Opzoeken zaak"
R2. Flow from E2 to E4 "3. Registeren document bij zaak"
R3. Flow from E1 to E2 "2. Document + metadata"
