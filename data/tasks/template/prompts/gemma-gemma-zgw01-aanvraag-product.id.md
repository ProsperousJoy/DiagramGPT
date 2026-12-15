Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 5 elemen dan 6 hubungan.
Judul: ZGW01 aanvraag product

Elemen:
E1. ApplicationComponent "E-formulieren publicatie-en-beheercomponent"
E2. ApplicationComponent "Gemeentelijke servicebuscomponent"
E3. ApplicationComponent "Zaakregistratiecomponent"
E4. ApplicationComponent "Zaaktypecataloguscomponent"
E5. ApplicationComponent "Zaakafhandelcomponent"

Hubungan:
R1. Flow dari E1 ke E2 "3a. aanvraag product of dienst"
R2. Flow dari E2 ke E5 "3b. aanvraag product of dienst"
R3. Flow dari E2 ke E1 "2a. opvragen zaaktype"
R4. Flow dari E2 ke E1 "1a. opvragen uniek zaaknummer"
R5. Flow dari E3 ke E2 "1b. uniek zaaknummer"
R6. Flow dari E4 ke E2 "2b. opvragen zaaktype"
