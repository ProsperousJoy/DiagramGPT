Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 30 relationships.
Title: 097_Raft_Connection

Elements:
E1. Node "CN1"
E2. TechnologyInterface "Quorum CN1 RAFT 41000" (inside E1)
E3. Node "CN2"
E4. Node "CN3"
E5. TechnologyInterface "Quorum CN2 RAFT 41000" (inside E3)
E6. TechnologyInterface "Quorum CN3 RAFT 41000" (inside E4)
E7. Node "Gateway"
E8. TechnologyInterface "Quorum GW RAFT 41000"
E9. Node "CN4"
E10. Node "CN5"
E11. TechnologyInterface "Quorum CN4 RAFT 41000" (inside E9)
E12. TechnologyInterface "Quorum CN5 RAFT 41000" (inside E10)

Relationships:
R1. Flow from E2 to E6
R2. Flow from E2 to E5
R3. Flow from E2 to E8
R4. Flow from E2 to E11
R5. Flow from E2 to E12
R6. Flow from E5 to E2
R7. Flow from E5 to E11
R8. Flow from E5 to E8
R9. Flow from E5 to E6
R10. Flow from E5 to E12
R11. Flow from E6 to E12
R12. Flow from E6 to E2
R13. Flow from E6 to E8
R14. Flow from E6 to E5
R15. Flow from E6 to E11
R16. Flow from E11 to E5
R17. Flow from E11 to E12
R18. Flow from E11 to E8
R19. Flow from E11 to E2
R20. Flow from E11 to E6
R21. Flow from E12 to E11
R22. Flow from E12 to E6
R23. Flow from E12 to E8
R24. Flow from E12 to E5
R25. Flow from E12 to E2
R26. Flow from E8 to E5
R27. Flow from E8 to E2
R28. Flow from E8 to E6
R29. Flow from E8 to E12
R30. Flow from E8 to E11
