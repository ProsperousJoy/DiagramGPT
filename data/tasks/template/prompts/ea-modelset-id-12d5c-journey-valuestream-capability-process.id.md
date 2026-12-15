Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 23 elemen dan 42 hubungan.
Judul: Journey-ValueStream-Capability-Process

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
E12. Capability "L1 Capability 01"
E13. Capability "L2 Capability 02"
E14. Capability "L2 Capability 01.01" (di dalam E12)
E15. Capability "L2 Capability 01.02" (di dalam E12)
E16. Capability "L2 Capability 01.03" (di dalam E12)
E17. BusinessProcess "Process Step 3"
E18. BusinessProcess "Process Step 1"
E19. BusinessProcess "Process Step 2"
E20. BusinessProcess "Process Step 5"
E21. BusinessProcess "Process Step 4"
E22. BusinessActor "Business Actor 1"
E23. BusinessActor "Business Actor 2"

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
R15. Triggering dari E18 ke E19
R16. Realization dari E18 ke E14
R17. Realization dari E18 ke E12
R18. Triggering dari E19 ke E17
R19. Triggering dari E19 ke E21
R20. Realization dari E19 ke E14
R21. Realization dari E19 ke E15
R22. Realization dari E19 ke E12
R23. Triggering dari E17 ke E20
R24. Realization dari E17 ke E15
R25. Realization dari E17 ke E16
R26. Realization dari E17 ke E12
R27. Triggering dari E21 ke E20
R28. Realization dari E21 ke E13
R29. Realization dari E21 ke E12
R30. Realization dari E20 ke E13
R31. Serving dari E12 ke E7
R32. Serving dari E16 ke E10
R33. Serving dari E14 ke E8
R34. Serving dari E14 ke E9
R35. Serving dari E15 ke E9
R36. Serving dari E13 ke E7
R37. Serving dari E13 ke E11
R38. Assignment dari E22 ke E18
R39. Assignment dari E22 ke E19
R40. Assignment dari E22 ke E17
R41. Assignment dari E22 ke E21
R42. Assignment dari E23 ke E20
