Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 17 relationships.
Title: Overerving zaakgericht werken

Elements:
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

Relationships:
R1. Realization from E2 to E5
R2. Aggregation from E5 to E21
R3. Aggregation from E5 to E17
R4. Aggregation from E5 to E12
R5. Aggregation from E5 to E11
R6. Aggregation from E5 to E9
R7. Aggregation from E5 to E19
R8. Aggregation from E5 to E14
R9. Aggregation from E5 to E6
R10. Specialization from E7 to E2
R11. Specialization from E8 to E2
R12. Specialization from E10 to E7
R13. Specialization from E13 to E7
R14. Specialization from E20 to E7
R15. Specialization from E15 to E7
R16. Specialization from E18 to E7
R17. Specialization from E22 to E7
