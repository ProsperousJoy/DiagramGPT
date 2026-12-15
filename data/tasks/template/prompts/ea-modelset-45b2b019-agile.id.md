Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 13 hubungan.
Judul: agile

Elemen:
E1. BusinessProcess "Epic Backlog"
E2. BusinessProcess "Sprint Scoping"
E3. BusinessProcess "Iterative Data Architecture"
E4. BusinessProcess "Data Modelling"
E5. Label "A short term fine grain function with a fast cadence"
E6. Label "A long term coarse grain function with a slower cadence"
E7. BusinessFunction "Enhance Logical Model"
E8. BusinessFunction "Generate Physical Models"
E9. BusinessFunction "Enrich/harvest Conceptual Model"
E10. BusinessRole "Data Modeller"
E11. BusinessRole "Data Architect"

Hubungan:
R1. Assignment dari E11 ke E9 "assigned to"
R2. Serving dari E1 ke E3
R3. Association dari E3 ke E9
R4. Triggering dari E3 ke E3 "Slower cadence"
R5. Triggering dari E2 ke E4
R6. Triggering dari E4 ke E4 "Faster Cadence"
R7. Association dari E4 ke E7
R8. Assignment dari E10 ke E7 "assigned to"
R9. Assignment dari E10 ke E8 "assigned to"
R10. Line dari E6 ke E9
R11. Line dari E7 ke E5
R12. Triggering dari E7 ke E8
R13. Line dari E8 ke E5
