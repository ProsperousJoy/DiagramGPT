Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 9 relationships.
Title: Sales Process

Elements:
E1. BusinessProcess "Prospecting"
E2. BusinessProcess "Solutioning"
E3. BusinessProcess "Deal closing"
E4. BusinessProcess "Onboarding"
E5. ApplicationProcess "Create prospect"
E6. ApplicationProcess "Create Case and activities"
E7. ApplicationProcess "Change status"

Relationships:
R1. Triggering from E1 to E2
R2. Triggering from E2 to E3
R3. Triggering from E3 to E4
R4. Realization from E5 to E1
R5. Triggering from E5 to E6
R6. Realization from E6 to E2
R7. Realization from E6 to E3
R8. Triggering from E6 to E7
R9. Realization from E7 to E4
