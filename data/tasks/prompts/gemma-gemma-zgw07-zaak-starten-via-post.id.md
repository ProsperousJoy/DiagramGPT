Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 5 elemen dan 4 hubungan.
Judul: ZGW07 zaak starten via post

Elemen:
E1. ApplicationComponent "Scanning-en-imagingcomponent"
E2. ApplicationComponent "Documentbeheercomponent"
E3. ApplicationComponent "Zaakafhandelcomponent"
E4. ApplicationComponent "Zaakregistratiecomponent"
E5. ApplicationComponent "Zaaktypecataloguscomponent"

Hubungan:
R1. Flow dari E1 ke E2 "1. ingescand document"
R2. Flow dari E2 ke E3 "4. aanvraag product of dienst"
R3. Flow dari E4 ke E2 "2. ophalen uniek zaaknummer"
R4. Flow dari E5 ke E2 "3. Ophalen bijbehorend zaaktype"
