Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 6 elemen dan 5 hubungan.
Judul: ZGW09a Aanvullende Informatie via post

Elemen:
E1. ApplicationComponent "Scanning-en-imagingcomponent"
E2. ApplicationComponent "Documentbeheercomponent"
E3. ApplicationComponent "Zaakafhandelcomponent"
E4. ApplicationComponent "Zaakregistratiecomponent"
E5. ApplicationComponent "Zaaktypecataloguscomponent"
E6. ApplicationComponent "Documentregistratiecomponent"

Hubungan:
R1. Flow dari E1 ke E2 "1. ingescand document"
R2. Flow dari E2 ke E3 "4. Document + metadata"
R3. Flow dari E4 ke E2 "2. Opzoeken zaak"
R4. Flow dari E3 ke E6 "5. Registeren document bij zaak"
R5. Flow dari E5 ke E2 "3. Opzoeken zaaktype"
