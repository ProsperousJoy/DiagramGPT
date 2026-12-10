Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 6 elements and 15 relationships.
Title: GP02 Binnengemeentelijk beschikbaar stellen basis- en kerngegeven view

Elements:
E1. ApplicationComponent "Kernregistratiecomponent"
E2. ApplicationComponent "Specifiek zaakafhandelcomponent"
E3. ApplicationComponent "Terugmeldingen-registratiecomponent"
E4. ApplicationComponent "Basisregistratie"
E5. ApplicationComponent "Gegevensdistributiecomponent"
E6. ApplicationComponent "Gegevensmagazijncomponent"

Relationships:
R1. Flow from E1 to E2 "afnemen kerngegevens"
R2. Flow from E4 to E5 "levering kennisgevingen van mutaties"
R3. Flow from E3 to E1 "Melding gerede twijfel"
R4. Flow from E3 to E4 "Melding gerede twijfel"
R5. Flow from E2 to E1 "aanleveren kerngegevens"
R6. Flow from E2 to E3 "terugmelden gerede twijfel"
R7. Flow from E2 to E5 "instelllen distributieregels"
R8. Flow from E2 to E5 "instellen abonnementen"
R9. Flow from E2 to E4 "plaatsen afnemerindicaties"
R10. Flow from E5 to E2 "leveren kennisgevingen"
R11. Flow from E5 to E2 "synchroniseren gegevens"
R12. Flow from E5 to E6 "leveren kennisgevingen"
R13. Flow from E5 to E6 "synchroniseren gegevens"
R14. Flow from E6 to E5 "instellen abonnementen"
R15. Flow from E6 to E5 "instellen distributieregels"
