Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 4 elemen dan 3 hubungan.
Judul: ZGW09b Aanvullende informatie via Mijngemeente

Elemen:
E1. ApplicationComponent "Mijngemeentecomponent"
E2. ApplicationComponent "Zaakafhandelcomponent"
E3. ApplicationComponent "Zaakregistratiecomponent"
E4. ApplicationComponent "Documentregistratiecomponent"

Hubungan:
R1. Flow dari E3 ke E1 "1. Opzoeken zaak"
R2. Flow dari E2 ke E4 "3. Registeren document bij zaak"
R3. Flow dari E1 ke E2 "2. Document + metadata"
