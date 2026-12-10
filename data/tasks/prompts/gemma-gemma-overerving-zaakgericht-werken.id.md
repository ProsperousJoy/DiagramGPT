Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 22 elemen dan 17 hubungan.
Judul: Overerving zaakgericht werken

Elemen:
E1. Label "In deze view wordt gedefinieerd wat de procesondersteunende componenten zijn en wat de gedeelde functionaliteit en standaarden zijn"
E2. ApplicationComponent "Zaakafhandelcomponent"
E3. Label "Voor alle procesondersteunende componenten geldt dat de applicatiefunctie beheren zaken wordt ondersteund"
E4. Label "Voor de Generiek Zaakafhandelcomponent geldt dat de standaard ZGW API verplicht is"
E5. ApplicationService "Beheren van zaken"
E6. ApplicationService "Aanmaken zaak"
E7. ApplicationComponent "Specifiek zaakafhandelcomponent"
E8. ApplicationComponent "Generiek zaakafhandelcomponent"
E9. ApplicationService "Monitoren zaken"
E10. ApplicationComponent "Vergunning- Toezicht- Handhavingcomponent"
E11. ApplicationService "Tonen en bijwerken zaakdocumenten"
E12. ApplicationService "Tonen en bijwerken zaakgegevens"
E13. ApplicationComponent "Subsidiecomponent"
E14. ApplicationService "Uitwisselen van berichten met ketenpartners"
E15. ApplicationComponent "Budgetadvies- en schuldhulpverleningcomponent"
E16. Label "Een Meldingen openbare ruimtecomponent is een specifiek procesafhandelcomponent. Hiervoor geldt dat de standaard ZGW API aanbevolen is"
E17. ApplicationService "Ondersteunen zaakafhandeling"
E18. ApplicationComponent "Meldingen openbare ruimtecomponent"
E19. ApplicationService "Agenderen van zaken"
E20. ApplicationComponent "GBA-administratiecomponent"
E21. ApplicationService "Plannen van zaken"
E22. ApplicationComponent "Vergunning- Toezicht- en Handhavingcomponent fysieke leefomgeving"

Hubungan:
R1. Realization dari E2 ke E5
R2. Aggregation dari E5 ke E21
R3. Aggregation dari E5 ke E17
R4. Aggregation dari E5 ke E12
R5. Aggregation dari E5 ke E11
R6. Aggregation dari E5 ke E9
R7. Aggregation dari E5 ke E19
R8. Aggregation dari E5 ke E14
R9. Aggregation dari E5 ke E6
R10. Specialization dari E7 ke E2
R11. Specialization dari E8 ke E2
R12. Specialization dari E10 ke E7
R13. Specialization dari E13 ke E7
R14. Specialization dari E20 ke E7
R15. Specialization dari E15 ke E7
R16. Specialization dari E18 ke E7
R17. Specialization dari E22 ke E7
