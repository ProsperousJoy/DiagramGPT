Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 15 relationships.
Title: ex1b

Elements:
E1. ApplicationInterface "Web Front-End"
E2. ApplicationService "Enter Porfolio Updates"
E3. ApplicationService "Access Portfolio Information"
E4. ApplicationService "Access Invoice Information"
E5. ApplicationService "Claim Status"
E6. ApplicationService "Claim Submission"
E7. ApplicationComponent "VERSA-CLAIM"
E8. ApplicationCollaboration "Claims"
E9. ApplicationComponent "P-ADMIN"
E10. ApplicationCollaboration "Administration"
E11. ApplicationComponent "Online Insurance Porfolio and Claims Management"

Relationships:
R1. Triggering from E1 to E2
R2. Triggering from E1 to E3
R3. Triggering from E1 to E4
R4. Triggering from E1 to E5
R5. Triggering from E1 to E6
R6. Realization from E8 to E5
R7. Realization from E8 to E6
R8. Aggregation from E8 to E7
R9. Aggregation from E8 to E11
R10. Realization from E10 to E4
R11. Realization from E10 to E3
R12. Realization from E10 to E2
R13. Aggregation from E10 to E11
R14. Aggregation from E10 to E9
R15. Composition from E11 to E1
