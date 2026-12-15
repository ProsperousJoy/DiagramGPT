Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 4 elemen dan 3 hubungan.
Judul: ZGW02 zaaktype inladen

Elemen:
E1. ApplicationComponent "Generiek zaakafhandelcomponent"
E2. ApplicationComponent "Specifiek zaakafhandelcomponent"
E3. ApplicationComponent "Gemeentelijke servicebuscomponent"
E4. ApplicationComponent "Zaaktypecataloguscomponent"

Hubungan:
R1. Flow dari E3 ke E1 "opvragen zaaktype"
R2. Flow dari E3 ke E2 "opvragen zaaktype"
R3. Flow dari E4 ke E3 "opvragen zaaktype"
