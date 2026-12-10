Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 6 elemen dan 15 hubungan.
Judul: GP02 Binnengemeentelijk beschikbaar stellen basis- en kerngegeven view

Elemen:
E1. ApplicationComponent "Kernregistratiecomponent"
E2. ApplicationComponent "Specifiek zaakafhandelcomponent"
E3. ApplicationComponent "Terugmeldingen-registratiecomponent"
E4. ApplicationComponent "Basisregistratie"
E5. ApplicationComponent "Gegevensdistributiecomponent"
E6. ApplicationComponent "Gegevensmagazijncomponent"

Hubungan:
R1. Flow dari E1 ke E2 "afnemen kerngegevens"
R2. Flow dari E4 ke E5 "levering kennisgevingen van mutaties"
R3. Flow dari E3 ke E1 "Melding gerede twijfel"
R4. Flow dari E3 ke E4 "Melding gerede twijfel"
R5. Flow dari E2 ke E1 "aanleveren kerngegevens"
R6. Flow dari E2 ke E3 "terugmelden gerede twijfel"
R7. Flow dari E2 ke E5 "instelllen distributieregels"
R8. Flow dari E2 ke E5 "instellen abonnementen"
R9. Flow dari E2 ke E4 "plaatsen afnemerindicaties"
R10. Flow dari E5 ke E2 "leveren kennisgevingen"
R11. Flow dari E5 ke E2 "synchroniseren gegevens"
R12. Flow dari E5 ke E6 "leveren kennisgevingen"
R13. Flow dari E5 ke E6 "synchroniseren gegevens"
R14. Flow dari E6 ke E5 "instellen abonnementen"
R15. Flow dari E6 ke E5 "instellen distributieregels"
