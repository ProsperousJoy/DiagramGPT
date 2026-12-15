Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 22 elemen dan 34 hubungan.
Judul: Business View

Elemen:
E1. Capability "Software Project Management"
E2. BusinessCollaboration "Software Project Team"
E3. BusinessActor "Consumer"
E4. BusinessActor "Software Developer" (di dalam E2)
E5. BusinessActor "Tester" (di dalam E2)
E6. BusinessActor "Documentation Writer" (di dalam E2)
E7. BusinessActor "Translator" (di dalam E2)
E8. BusinessActor "Release Manager" (di dalam E2)
E9. CourseOfAction "Manage Software Project"
E10. BusinessProcess "Development Cycle"
E11. BusinessFunction "Create Software Module" (di dalam E10)
E12. BusinessFunction "Document Module" (di dalam E10)
E13. BusinessFunction "Translate Language" (di dalam E10)
E14. BusinessFunction "Publish Package" (di dalam E10)
E15. BusinessFunction "Create Code From Template" (di dalam E10)
E16. BusinessFunction "Build Release" (di dalam E10)
E17. BusinessFunction "Publish Release" (di dalam E10)
E18. BusinessFunction "Create Package" (di dalam E10)
E19. BusinessFunction "Write Code" (di dalam E10)
E20. BusinessFunction "Compile & Link" (di dalam E10)
E21. BusinessFunction "Test Module" (di dalam E10)
E22. BusinessFunction "Debug Module" (di dalam E10)

Hubungan:
R1. Realization dari E1 ke E9
R2. Assignment dari E2 ke E10
R3. Realization dari E10 ke E9
R4. Serving dari E12 ke E6
R5. Flow dari E12 ke E13
R6. Flow dari E12 ke E16
R7. Serving dari E20 ke E4
R8. Flow dari E20 ke E21
R9. Serving dari E19 ke E4
R10. Flow dari E19 ke E20
R11. Flow dari E19 ke E12
R12. Flow dari E19 ke E13
R13. Serving dari E13 ke E7
R14. Flow dari E13 ke E16
R15. Serving dari E22 ke E5
R16. Serving dari E22 ke E4
R17. Flow dari E22 ke E19
R18. Serving dari E11 ke E4
R19. Flow dari E11 ke E12
R20. Flow dari E11 ke E15
R21. Serving dari E21 ke E5
R22. Serving dari E21 ke E4
R23. Flow dari E21 ke E19
R24. Flow dari E21 ke E22
R25. Flow dari E21 ke E16
R26. Flow dari E16 ke E17
R27. Serving dari E16 ke E8
R28. Flow dari E17 ke E18
R29. Serving dari E17 ke E8
R30. Flow dari E18 ke E14
R31. Serving dari E18 ke E8
R32. Serving dari E14 ke E8
R33. Flow dari E15 ke E19
R34. Serving dari E15 ke E4
