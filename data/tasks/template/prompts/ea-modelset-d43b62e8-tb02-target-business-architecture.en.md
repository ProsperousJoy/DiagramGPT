Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 21 relationships.
Title: TB02 Target Business Architecture

Elements:
E1. Requirement "Use Service Desk to Manage ITSM Processes"
E2. Requirement "Managed technical Team via ITSM"
E3. BusinessFunction "Service Desk"
E4. BusinessFunction "Customer Support"
E5. BusinessFunction "Remote Infrastructure Support"
E6. BusinessFunction "Application Support"
E7. BusinessFunction "Mobile Engineering"
E8. BusinessProcess "Problem Management"
E9. BusinessProcess "Incident Management"
E10. Requirement "Use ITSM processes"
E11. BusinessProcess "Service Change Management"

Relationships:
R1. Composition from E5 to E9
R2. Composition from E5 to E8
R3. Realization from E5 to E2
R4. Composition from E5 to E11
R5. Composition from E3 to E9
R6. Composition from E3 to E8
R7. Realization from E3 to E1
R8. Composition from E3 to E11
R9. Composition from E6 to E9
R10. Composition from E6 to E8
R11. Realization from E6 to E2
R12. Composition from E6 to E11
R13. Composition from E4 to E11
R14. Composition from E4 to E8
R15. Composition from E7 to E8
R16. Composition from E7 to E9
R17. Realization from E7 to E2
R18. Composition from E7 to E11
R19. Realization from E9 to E10
R20. Realization from E8 to E10
R21. Realization from E11 to E10
