Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 9 relationships.
Title: ex1c

Elements:
E1. Requirement "Provide Online Portfolio and Claims Management"
E2. Requirement "Provide Online Portfolio Information"
E3. Requirement "Provide Online Claim Information"
E4. Requirement "Provide Online Claim Submission"
E5. Product "Online Insurance Portfolio and Claims Management"
E6. Contract "Online Insurance Portfolio and Claims Management Contract" (inside E5)
E7. ApplicationService "Enter Porfolio Updates" (inside E5)
E8. ApplicationService "Access Portfolio Information" (inside E5)
E9. ApplicationService "Access Invoice Information" (inside E5)
E10. ApplicationService "Claim Status" (inside E5)
E11. ApplicationService "Claim Submission" (inside E5)

Relationships:
R1. Aggregation from E1 to E4
R2. Aggregation from E1 to E2
R3. Aggregation from E1 to E3
R4. Realization from E5 to E1
R5. Realization from E9 to E2
R6. Realization from E8 to E2
R7. Realization from E10 to E3
R8. Realization from E11 to E4
R9. Realization from E7 to E2
