Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 14 relationships.
Title: Toelichting schuldhulpverlening

Elements:
E1. BusinessFunction "Uitvoering Sociaal Domein"
E2. BusinessFunction "Producten- en dienstenrealisatie sociaal domein" (inside E1)
E3. BusinessFunction "Budgetbeheer" (inside E2)
E4. BusinessFunction "Schuldhulpverlening" (inside E2)
E5. BusinessFunction "Voorzieningenverstrekking" (inside E2)
E6. BusinessFunction "Casusregievoering sociaal domein" (inside E1)
E7. ApplicationService "Beheren van budgetbeheer"
E8. ApplicationService "Beheren van schuldhulpverleningen"
E9. ApplicationService "Ontvangen van (vroeg)signalen"
E10. ApplicationService "Beheren van voorzieningenverstrekkingen"
E11. ApplicationService "Bieden van triage- en diagnose-instrumenten"
E12. ApplicationService "Beheren van casusregievoering"
E13. ApplicationService "Beheren van groepstraject"
E14. ApplicationComponent "Budgetadvies- en schuldhulpverleningcomponent"
E15. ApplicationComponent "Schuldenadministratiecomponent"
E16. ApplicationComponent "Regiecomponent"

Relationships:
R1. Serving from E8 to E4
R2. Realization from E15 to E8
R3. Serving from E7 to E3
R4. Realization from E14 to E7
R5. Serving from E10 to E5
R6. Serving from E11 to E6
R7. Serving from E12 to E6
R8. Serving from E13 to E6
R9. Serving from E9 to E4
R10. Realization from E16 to E13
R11. Realization from E16 to E10
R12. Realization from E16 to E11
R13. Realization from E16 to E9
R14. Realization from E16 to E12
