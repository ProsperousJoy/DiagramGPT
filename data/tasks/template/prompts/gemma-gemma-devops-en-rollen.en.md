Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 18 elements and 10 relationships.
Title: DevOps en rollen

Elements:
E1. BusinessProcess "Development"
E2. BusinessProcess "Operations"
E3. BusinessProcess "Plan" (inside E1)
E4. BusinessProcess "Release" (inside E2)
E5. BusinessRole "Product Owner" (inside E3)
E6. BusinessRole "DevOps Engineer" (inside E7)
E7. BusinessCollaboration "DevOps team" (inside E3)
E8. BusinessProcess "Develop" (inside E1)
E9. BusinessProcess "Deploy" (inside E2)
E10. Label "Alle rollen in het DevOps team" (inside E7)
E11. BusinessProcess "Build" (inside E1)
E12. BusinessProcess "Operate & Monitor" (inside E2)
E13. BusinessRole "Ontwikkelaar" (inside E11)
E14. BusinessRole "Beheerder (Ops)" (inside E12)
E15. BusinessRole "Support / Monitoring" (inside E7)
E16. BusinessProcess "Test" (inside E1)
E17. BusinessProcess "Secure & Feedback" (inside E2)
E18. BusinessRole "Tester / QA" (inside E7)

Relationships:
R1. Triggering from E3 to E8
R2. Association with isDirected=true from E7 to E7
R3. Triggering from E11 to E16
R4. Triggering from E16 to E4
R5. Triggering from E8 to E11
R6. Triggering from E12 to E17
R7. Triggering from E17 to E3
R8. Triggering from E4 to E9
R9. Triggering from E9 to E12
R10. Line from E7 to E10
