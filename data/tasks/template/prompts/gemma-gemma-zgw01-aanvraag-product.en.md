Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 5 elements and 6 relationships.
Title: ZGW01 aanvraag product

Elements:
E1. ApplicationComponent "E-formulieren publicatie-en-beheercomponent"
E2. ApplicationComponent "Gemeentelijke servicebuscomponent"
E3. ApplicationComponent "Zaakregistratiecomponent"
E4. ApplicationComponent "Zaaktypecataloguscomponent"
E5. ApplicationComponent "Zaakafhandelcomponent"

Relationships:
R1. Flow from E1 to E2 "3a. aanvraag product of dienst"
R2. Flow from E2 to E5 "3b. aanvraag product of dienst"
R3. Flow from E2 to E1 "2a. opvragen zaaktype"
R4. Flow from E2 to E1 "1a. opvragen uniek zaaknummer"
R5. Flow from E3 to E2 "1b. uniek zaaknummer"
R6. Flow from E4 to E2 "2b. opvragen zaaktype"
