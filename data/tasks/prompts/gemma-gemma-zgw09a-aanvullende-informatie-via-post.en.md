Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 6 elements and 5 relationships.
Title: ZGW09a Aanvullende Informatie via post

Elements:
E1. ApplicationComponent "Scanning-en-imagingcomponent"
E2. ApplicationComponent "Documentbeheercomponent"
E3. ApplicationComponent "Zaakafhandelcomponent"
E4. ApplicationComponent "Zaakregistratiecomponent"
E5. ApplicationComponent "Zaaktypecataloguscomponent"
E6. ApplicationComponent "Documentregistratiecomponent"

Relationships:
R1. Flow from E1 to E2 "1. ingescand document"
R2. Flow from E2 to E3 "4. Document + metadata"
R3. Flow from E4 to E2 "2. Opzoeken zaak"
R4. Flow from E3 to E6 "5. Registeren document bij zaak"
R5. Flow from E5 to E2 "3. Opzoeken zaaktype"
