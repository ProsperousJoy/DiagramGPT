Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 18 elemen dan 10 hubungan.
Judul: DevOps en rollen

Elemen:
E1. BusinessProcess "Development"
E2. BusinessProcess "Operations"
E3. BusinessProcess "Plan" (di dalam E1)
E4. BusinessProcess "Release" (di dalam E2)
E5. BusinessRole "Product Owner" (di dalam E3)
E6. BusinessRole "DevOps Engineer" (di dalam E7)
E7. BusinessCollaboration "DevOps team" (di dalam E3)
E8. BusinessProcess "Develop" (di dalam E1)
E9. BusinessProcess "Deploy" (di dalam E2)
E10. Label "Alle rollen in het DevOps team" (di dalam E7)
E11. BusinessProcess "Build" (di dalam E1)
E12. BusinessProcess "Operate & Monitor" (di dalam E2)
E13. BusinessRole "Ontwikkelaar" (di dalam E11)
E14. BusinessRole "Beheerder (Ops)" (di dalam E12)
E15. BusinessRole "Support / Monitoring" (di dalam E7)
E16. BusinessProcess "Test" (di dalam E1)
E17. BusinessProcess "Secure & Feedback" (di dalam E2)
E18. BusinessRole "Tester / QA" (di dalam E7)

Hubungan:
R1. Triggering dari E3 ke E8
R2. Association dengan isDirected=true dari E7 ke E7
R3. Triggering dari E11 ke E16
R4. Triggering dari E16 ke E4
R5. Triggering dari E8 ke E11
R6. Triggering dari E12 ke E17
R7. Triggering dari E17 ke E3
R8. Triggering dari E4 ke E9
R9. Triggering dari E9 ke E12
R10. Line dari E7 ke E10
