Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 15 relationships.
Title: RCT02 Procesondersteunende systemen en overerving van functies

Elements:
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

Relationships:
R1. Realization from E1 to E2
R2. Aggregation from E2 to E12
R3. Aggregation from E2 to E3
R4. Aggregation from E2 to E8
R5. Aggregation from E2 to E6
R6. Aggregation from E2 to E16
R7. Aggregation from E2 to E10
R8. Aggregation from E2 to E14
R9. Specialization from E5 to E1
R10. Specialization from E4 to E1
R11. Specialization from E7 to E5
R12. Specialization from E9 to E5
R13. Specialization from E13 to E5
R14. Specialization from E11 to E5
R15. Specialization from E15 to E5
