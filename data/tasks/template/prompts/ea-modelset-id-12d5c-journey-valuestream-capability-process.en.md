Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 23 elements and 42 relationships.
Title: Journey-ValueStream-Capability-Process

Elements:
E1. CourseOfAction "Journey Stage 1"
E2. CourseOfAction "Journey Stage 2"
E3. CourseOfAction "Journey Stage 3"
E4. CourseOfAction "Journey Stage 4"
E5. CourseOfAction "Journey Stage 5"
E6. CourseOfAction "Journey Stage 6"
E7. ValueStream "Value Stream"
E8. ValueStream "Value Stage 1" (inside E7)
E9. ValueStream "Value Stage 2" (inside E7)
E10. ValueStream "Value Stage 3" (inside E7)
E11. ValueStream "Value Stage 4" (inside E7)
E12. Capability "L1 Capability 01"
E13. Capability "L2 Capability 02"
E14. Capability "L2 Capability 01.01" (inside E12)
E15. Capability "L2 Capability 01.02" (inside E12)
E16. Capability "L2 Capability 01.03" (inside E12)
E17. BusinessProcess "Process Step 3"
E18. BusinessProcess "Process Step 1"
E19. BusinessProcess "Process Step 2"
E20. BusinessProcess "Process Step 5"
E21. BusinessProcess "Process Step 4"
E22. BusinessActor "Business Actor 1"
E23. BusinessActor "Business Actor 2"

Relationships:
R1. Triggering from E10 to E11
R2. Realization from E10 to E3
R3. Realization from E10 to E4
R4. Triggering from E8 to E9
R5. Realization from E8 to E1
R6. Realization from E8 to E2
R7. Realization from E11 to E5
R8. Triggering from E9 to E10
R9. Realization from E9 to E3
R10. Triggering from E1 to E2
R11. Triggering from E2 to E3
R12. Triggering from E3 to E4
R13. Triggering from E4 to E5
R14. Triggering from E5 to E6
R15. Triggering from E18 to E19
R16. Realization from E18 to E14
R17. Realization from E18 to E12
R18. Triggering from E19 to E17
R19. Triggering from E19 to E21
R20. Realization from E19 to E14
R21. Realization from E19 to E15
R22. Realization from E19 to E12
R23. Triggering from E17 to E20
R24. Realization from E17 to E15
R25. Realization from E17 to E16
R26. Realization from E17 to E12
R27. Triggering from E21 to E20
R28. Realization from E21 to E13
R29. Realization from E21 to E12
R30. Realization from E20 to E13
R31. Serving from E12 to E7
R32. Serving from E16 to E10
R33. Serving from E14 to E8
R34. Serving from E14 to E9
R35. Serving from E15 to E9
R36. Serving from E13 to E7
R37. Serving from E13 to E11
R38. Assignment from E22 to E18
R39. Assignment from E22 to E19
R40. Assignment from E22 to E17
R41. Assignment from E22 to E21
R42. Assignment from E23 to E20
