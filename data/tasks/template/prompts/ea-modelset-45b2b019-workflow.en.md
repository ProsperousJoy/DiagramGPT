Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 18 elements and 13 relationships.
Title: Workflow

Elements:
E1. BusinessRole "Member"
E2. BusinessRole "Workshop Team"
E3. BusinessRole "Author"
E4. BusinessRole "Team Lead"
E5. BusinessRole "Reviewers"
E6. BusinessProcess "Phase I - Initial Outline"
E7. BusinessProcess "QR1/2"
E8. BusinessProcess "Internal interview (review)"
E9. BusinessProcess "Phase II - In-depth Research,"
E10. BusinessProcess "QR3/4"
E11. BusinessProcess "External Interviews"
E12. BusinessProcess "Phase III - Inititial assembly"
E13. BusinessProcess "QR5"
E14. BusinessProcess "review draft blueprint"
E15. BusinessProcess "Phase III - Final assembly"
E16. BusinessProcess "QR6"
E17. BusinessProcess "Submit to publishing"
E18. BusinessProcess "Workshop=inize"

Relationships:
R1. Triggering from E6 to E7
R2. Triggering from E12 to E13
R3. Triggering from E9 to E10
R4. Serving from E9 to E11
R5. Triggering from E15 to E16
R6. Triggering from E17 to E18
R7. Triggering from E8 to E9
R8. Triggering from E7 to E8
R9. Triggering from E10 to E12
R10. Triggering from E13 to E14
R11. Triggering from E16 to E17
R12. Triggering from E14 to E15
R13. Assignment from E2 to E18
