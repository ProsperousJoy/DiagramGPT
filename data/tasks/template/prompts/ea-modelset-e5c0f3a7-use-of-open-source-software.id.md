Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 24 hubungan.
Judul: Use of Open Source Software

Elemen:
E1. Grouping "Selecting Opensource Software"
E2. BusinessProcess "Use Open Source Software Without Modification" (di dalam E1)
E3. BusinessEvent "Developing a solution" (di dalam E1)
E4. BusinessProcess "Verify Open Source Software Ownership or Licence" (di dalam E1)
E5. BusinessProcess "Evaluate Support Options" (di dalam E1)
E6. BusinessProcess "Register to Open Resource Exchange" (di dalam E1)
E7. OrJunction "Junction" (di dalam E1)
E8. OrJunction "Junction" (di dalam E1)
E9. BusinessProcess "Use Open Source Software With Modifications" (di dalam E1)
E10. BusinessProcess "Actively and Fairly Consider Open Source Software" (di dalam E1)
E11. Constraint "Avoid Open Core"
E12. Principle "Open Source Standard"
E13. Constraint "Selecting Open Source Software First"
E14. Requirement "C.2.3.8.1 Use open standards and open source software first"
E15. Driver "Mandatory Procedures for Enterprise Architecture Assessment"
E16. Principle "Directive on Management of Information Technology"
E17. Requirement "A strong user community"
E18. Requirement "A strong developer community"
E19. Requirement "User documentation"
E20. Requirement "Security Assessments"

Hubungan:
R1. Association dari E16 ke E15 "Associated"
R2. Influence dari E14 ke E13
R3. Association dari E15 ke E14
R4. Association dari E10 ke E11
R5. Association dari E10 ke E13
R6. Association dari E10 ke E17
R7. Association dari E10 ke E18
R8. Association dari E10 ke E19
R9. Association dari E10 ke E20
R10. Realization dari E11 ke E12
R11. Realization dari E13 ke E12
R12. Realization dari E18 ke E12
R13. Realization dari E17 ke E12
R14. Realization dari E19 ke E12
R15. Realization dari E20 ke E12
R16. Flow dari E2 ke E8
R17. Flow dari E8 ke E6
R18. Flow dari E10 ke E4
R19. Flow dari E3 ke E10
R20. Flow dari E9 ke E8
R21. Flow dari E4 ke E5
R22. Flow dari E5 ke E7
R23. Flow dari E7 ke E2
R24. Flow dari E7 ke E9
