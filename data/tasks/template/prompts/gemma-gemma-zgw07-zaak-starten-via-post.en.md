Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 5 elements and 4 relationships.
Title: ZGW07 zaak starten via post

Elements:
E1. ApplicationComponent "Scanning-en-imagingcomponent"
E2. ApplicationComponent "Documentbeheercomponent"
E3. ApplicationComponent "Zaakafhandelcomponent"
E4. ApplicationComponent "Zaakregistratiecomponent"
E5. ApplicationComponent "Zaaktypecataloguscomponent"

Relationships:
R1. Flow from E1 to E2 "1. ingescand document"
R2. Flow from E2 to E3 "4. aanvraag product of dienst"
R3. Flow from E4 to E2 "2. ophalen uniek zaaknummer"
R4. Flow from E5 to E2 "3. Ophalen bijbehorend zaaktype"
