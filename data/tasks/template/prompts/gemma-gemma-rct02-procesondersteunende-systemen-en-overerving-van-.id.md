Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 15 hubungan.
Judul: RCT02 Procesondersteunende systemen en overerving van functies

Elemen:
E1. ApplicationComponent "Zaakafhandelcomponent"
E2. ApplicationService "Beheren van zaken"
E3. ApplicationService "Aanmaken zaak"
E4. ApplicationComponent "Generiek zaakafhandelcomponent"
E5. ApplicationComponent "Specifiek zaakafhandelcomponent"
E6. ApplicationService "Monitoren zaken"
E7. ApplicationComponent "Vergunning- Toezicht- Handhavingcomponent"
E8. ApplicationService "Tonen en bijwerken zaakdocumenten"
E9. ApplicationComponent "Subsidiecomponent"
E10. ApplicationService "Tonen en bijwerken zaakgegevens"
E11. ApplicationComponent "Budgetadvies- en schuldhulpverleningcomponent"
E12. ApplicationService "Uitwisselen van berichten met ketenpartners"
E13. ApplicationComponent "GBA-administratiecomponent"
E14. ApplicationService "Ondersteunen zaakafhandeling"
E15. ApplicationComponent "Meldingen openbare ruimtecomponent"
E16. ApplicationService "Agenderen van zaken"

Hubungan:
R1. Realization dari E1 ke E2
R2. Aggregation dari E2 ke E12
R3. Aggregation dari E2 ke E3
R4. Aggregation dari E2 ke E8
R5. Aggregation dari E2 ke E6
R6. Aggregation dari E2 ke E16
R7. Aggregation dari E2 ke E10
R8. Aggregation dari E2 ke E14
R9. Specialization dari E5 ke E1
R10. Specialization dari E4 ke E1
R11. Specialization dari E7 ke E5
R12. Specialization dari E9 ke E5
R13. Specialization dari E13 ke E5
R14. Specialization dari E11 ke E5
R15. Specialization dari E15 ke E5
