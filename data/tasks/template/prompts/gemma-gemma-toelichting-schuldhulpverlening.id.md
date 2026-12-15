Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 14 hubungan.
Judul: Toelichting schuldhulpverlening

Elemen:
E1. BusinessFunction "Uitvoering Sociaal Domein"
E2. BusinessFunction "Producten- en dienstenrealisatie sociaal domein" (di dalam E1)
E3. BusinessFunction "Budgetbeheer" (di dalam E2)
E4. BusinessFunction "Schuldhulpverlening" (di dalam E2)
E5. BusinessFunction "Voorzieningenverstrekking" (di dalam E2)
E6. BusinessFunction "Casusregievoering sociaal domein" (di dalam E1)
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

Hubungan:
R1. Serving dari E8 ke E4
R2. Realization dari E15 ke E8
R3. Serving dari E7 ke E3
R4. Realization dari E14 ke E7
R5. Serving dari E10 ke E5
R6. Serving dari E11 ke E6
R7. Serving dari E12 ke E6
R8. Serving dari E13 ke E6
R9. Serving dari E9 ke E4
R10. Realization dari E16 ke E13
R11. Realization dari E16 ke E10
R12. Realization dari E16 ke E11
R13. Realization dari E16 ke E9
R14. Realization dari E16 ke E12
