Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 5 elemen dan 4 hubungan.
Judul: GP01 Beschikbaar stellen managementinformatie view

Elemen:
E1. ApplicationComponent "Kernregistratiecomponent"
E2. ApplicationComponent "Specifiek zaakafhandelcomponent"
E3. ApplicationComponent "Data-warehousecomponent"
E4. ApplicationComponent "BI-component"
E5. ApplicationComponent "Gegevensmagazijncomponent"

Hubungan:
R1. Flow dari E1 ke E3 "gegevenslevering"
R2. Flow dari E2 ke E3 "gegevenslevering"
R3. Flow dari E5 ke E3 "gegevenslevering"
R4. Flow dari E4 ke E3 "opvragen gegevens"
