Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 25 hubungan.
Judul: Journey-ValueStream-Process

Elemen:
E1. CourseOfAction "Journey Stage 1"
E2. CourseOfAction "Journey Stage 2"
E3. CourseOfAction "Journey Stage 3"
E4. CourseOfAction "Journey Stage 4"
E5. CourseOfAction "Journey Stage 5"
E6. CourseOfAction "Journey Stage 6"
E7. ValueStream "Value Stream"
E8. ValueStream "Value Stage 1" (di dalam E7)
E9. ValueStream "Value Stage 2" (di dalam E7)
E10. ValueStream "Value Stage 3" (di dalam E7)
E11. ValueStream "Value Stage 4" (di dalam E7)
E12. BusinessProcess "Process Step 3"
E13. BusinessProcess "Process Step 1"
E14. BusinessProcess "Process Step 2"
E15. BusinessProcess "Process Step 5"
E16. BusinessProcess "Process Step 4"

Hubungan:
R1. Triggering dari E10 ke E11
R2. Realization dari E10 ke E3
R3. Realization dari E10 ke E4
R4. Triggering dari E8 ke E9
R5. Realization dari E8 ke E1
R6. Realization dari E8 ke E2
R7. Realization dari E11 ke E5
R8. Triggering dari E9 ke E10
R9. Realization dari E9 ke E3
R10. Triggering dari E1 ke E2
R11. Triggering dari E2 ke E3
R12. Triggering dari E3 ke E4
R13. Triggering dari E4 ke E5
R14. Triggering dari E5 ke E6
R15. Triggering dari E13 ke E14
R16. Realization dari E13 ke E8
R17. Triggering dari E14 ke E12
R18. Triggering dari E14 ke E16
R19. Realization dari E14 ke E8
R20. Realization dari E14 ke E9
R21. Triggering dari E12 ke E15
R22. Realization dari E12 ke E10
R23. Triggering dari E16 ke E15
R24. Realization dari E16 ke E10
R25. Realization dari E15 ke E11
