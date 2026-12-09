Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 4 elements and 3 relationships.
Title: ZGW02 zaaktype inladen

Elements:
E1. ApplicationComponent "Generiek zaakafhandelcomponent"
E2. ApplicationComponent "Specifiek zaakafhandelcomponent"
E3. ApplicationComponent "Gemeentelijke servicebuscomponent"
E4. ApplicationComponent "Zaaktypecataloguscomponent"

Relationships:
R1. Flow from E3 to E1 "opvragen zaaktype"
R2. Flow from E3 to E2 "opvragen zaaktype"
R3. Flow from E4 to E3 "opvragen zaaktype"
