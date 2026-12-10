Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 17 elemen dan 13 hubungan.
Judul: Derivation Rules

Elemen:
E1. Label "DR01 e DR08"
E2. Label "DR05 e DR06"
E3. BusinessActor "a"
E4. BusinessProcess "c2"
E5. BusinessProcess "b"
E6. BusinessProcess "a"
E7. BusinessProcess "c"
E8. BusinessProcess "c1"
E9. Label "DR02, DR04 e DR07"
E10. ApplicationService "c"
E11. ApplicationComponent "a"
E12. ApplicationFunction "b"
E13. TechnologyService "c"
E14. Label "DR03"
E15. BusinessProcess "c"
E16. ApplicationFunction "a"
E17. ApplicationService "b"

Hubungan:
R1. Specialization dari E6 ke E5
R2. Triggering dari E6 ke E5
R3. Specialization dari E5 ke E7
R4. Triggering dari E5 ke E7
R5. Flow dari E5 ke E8
R6. Assignment dari E11 ke E12
R7. Triggering dari E11 ke E12
R8. Realization dari E12 ke E10
R9. Realization dari E16 ke E17
R10. Serving dari E17 ke E15
R11. Serving dari E13 ke E12
R12. Assignment dari E3 ke E5
R13. Flow dari E4 ke E5
