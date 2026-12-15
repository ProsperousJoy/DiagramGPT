Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 25 relationships.
Title: Journey-ValueStream-Process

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
E12. BusinessProcess "Process Step 3"
E13. BusinessProcess "Process Step 1"
E14. BusinessProcess "Process Step 2"
E15. BusinessProcess "Process Step 5"
E16. BusinessProcess "Process Step 4"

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
R15. Triggering from E13 to E14
R16. Realization from E13 to E8
R17. Triggering from E14 to E12
R18. Triggering from E14 to E16
R19. Realization from E14 to E8
R20. Realization from E14 to E9
R21. Triggering from E12 to E15
R22. Realization from E12 to E10
R23. Triggering from E16 to E15
R24. Realization from E16 to E10
R25. Realization from E15 to E11
