Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 30 relationships.
Title: 098_Constellation_Connection

Elements:
E1. Node "CN1"
E2. TechnologyInterface "Constellation CN1 9000" (inside E1)
E3. Node "CN2"
E4. Node "CN3"
E5. TechnologyInterface "Constellation CN2 9000" (inside E3)
E6. TechnologyInterface "Constellation CN3 9000" (inside E4)
E7. Node "Gateway"
E8. TechnologyInterface "Constellation GW 9000" (inside E7)
E9. Node "CN4"
E10. Node "CN5"
E11. TechnologyInterface "Constellation CN4 9000" (inside E9)
E12. TechnologyInterface "Constellation CN5 9000" (inside E10)

Relationships:
R1. Flow from E2 to E11
R2. Flow from E2 to E5
R3. Flow from E2 to E12
R4. Flow from E2 to E8
R5. Flow from E2 to E6
R6. Flow from E5 to E2
R7. Flow from E5 to E11
R8. Flow from E5 to E12
R9. Flow from E5 to E6
R10. Flow from E5 to E8
R11. Flow from E6 to E11
R12. Flow from E6 to E5
R13. Flow from E6 to E12
R14. Flow from E6 to E8
R15. Flow from E6 to E2
R16. Flow from E11 to E2
R17. Flow from E11 to E5
R18. Flow from E11 to E12
R19. Flow from E11 to E6
R20. Flow from E11 to E8
R21. Flow from E12 to E2
R22. Flow from E12 to E5
R23. Flow from E12 to E11
R24. Flow from E12 to E6
R25. Flow from E12 to E8
R26. Flow from E8 to E2
R27. Flow from E8 to E5
R28. Flow from E8 to E6
R29. Flow from E8 to E11
R30. Flow from E8 to E12
