Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 3 elements and 2 relationships.
Title: ZGW03 registreren zaak

Elements:
E1. ApplicationComponent "Zaakafhandelcomponent"
E2. ApplicationComponent "Zaakregistratiecomponent"
E3. ApplicationComponent "Documentregistratiecomponent"

Relationships:
R1. Flow from E1 to E3 "1b. registratie zaakdocumenten"
R2. Flow from E1 to E2 "1a. registreren aanvraag als zaak"
