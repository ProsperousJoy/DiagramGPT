Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 34 relationships.
Title: Business View

Elements:
E1. Capability "Software Project Management"
E2. BusinessCollaboration "Software Project Team"
E3. BusinessActor "Consumer"
E4. BusinessActor "Software Developer" (inside E2)
E5. BusinessActor "Tester" (inside E2)
E6. BusinessActor "Documentation Writer" (inside E2)
E7. BusinessActor "Translator" (inside E2)
E8. BusinessActor "Release Manager" (inside E2)
E9. CourseOfAction "Manage Software Project"
E10. BusinessProcess "Development Cycle"
E11. BusinessFunction "Create Software Module" (inside E10)
E12. BusinessFunction "Document Module" (inside E10)
E13. BusinessFunction "Translate Language" (inside E10)
E14. BusinessFunction "Publish Package" (inside E10)
E15. BusinessFunction "Create Code From Template" (inside E10)
E16. BusinessFunction "Build Release" (inside E10)
E17. BusinessFunction "Publish Release" (inside E10)
E18. BusinessFunction "Create Package" (inside E10)
E19. BusinessFunction "Write Code" (inside E10)
E20. BusinessFunction "Compile & Link" (inside E10)
E21. BusinessFunction "Test Module" (inside E10)
E22. BusinessFunction "Debug Module" (inside E10)

Relationships:
R1. Realization from E1 to E9
R2. Assignment from E2 to E10
R3. Realization from E10 to E9
R4. Serving from E12 to E6
R5. Flow from E12 to E13
R6. Flow from E12 to E16
R7. Serving from E20 to E4
R8. Flow from E20 to E21
R9. Serving from E19 to E4
R10. Flow from E19 to E20
R11. Flow from E19 to E12
R12. Flow from E19 to E13
R13. Serving from E13 to E7
R14. Flow from E13 to E16
R15. Serving from E22 to E5
R16. Serving from E22 to E4
R17. Flow from E22 to E19
R18. Serving from E11 to E4
R19. Flow from E11 to E12
R20. Flow from E11 to E15
R21. Serving from E21 to E5
R22. Serving from E21 to E4
R23. Flow from E21 to E19
R24. Flow from E21 to E22
R25. Flow from E21 to E16
R26. Flow from E16 to E17
R27. Serving from E16 to E8
R28. Flow from E17 to E18
R29. Serving from E17 to E8
R30. Flow from E18 to E14
R31. Serving from E18 to E8
R32. Serving from E14 to E8
R33. Flow from E15 to E19
R34. Serving from E15 to E4
