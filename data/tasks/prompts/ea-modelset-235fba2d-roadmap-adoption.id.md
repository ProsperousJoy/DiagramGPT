Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 16 hubungan.
Judul: Roadmap: Adoption

Elemen:
E1. Gap "Migration of data to lightblue collections."
E2. Gap "Legacy consumers completely transition to lightblue."
E3. Plateau "Legacy (Current)"
E4. Plateau "Proxy movable data"
E5. Plateau "Proxy unmovable data"
E6. Plateau "lightblue"
E7. WorkPackage "TS6: Fancy Apps"
E8. WorkPackage "TS1: Core"
E9. WorkPackage "TS3: Aggregation"
E10. WorkPackage "TS5: RDBMS"
E11. WorkPackage "TS4: Async"
E12. WorkPackage "TS2: Documentation"

Hubungan:
R1. Triggering dari E3 ke E4
R2. Association dari E3 ke E1
R3. Association dari E4 ke E1
R4. Association dari E4 ke E2
R5. Triggering dari E4 ke E5
R6. Association dari E6 ke E2
R7. Triggering dari E5 ke E6
R8. Association dari E5 ke E2
R9. Triggering dari E8 ke E11
R10. Triggering dari E8 ke E9
R11. Triggering dari E8 ke E12
R12. Triggering dari E8 ke E7
R13. Realization dari E12 ke E6
R14. Triggering dari E9 ke E10
R15. Realization dari E9 ke E4
R16. Realization dari E10 ke E5
