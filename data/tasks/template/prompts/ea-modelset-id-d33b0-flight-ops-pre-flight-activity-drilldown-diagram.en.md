Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 19 elements and 18 relationships.
Title: Flight Ops Pre-Flight Activity Drilldown Diagram

Elements:
E1. BusinessRole "Crew Manager"
E2. BusinessProcess "Crew Tracking" (inside E1)
E3. BusinessEvent "Schedule Irregularity" (inside E2)
E4. BusinessProcess "Crew Pairing Maintenance" (inside E2)
E5. BusinessEvent "Crew Member Irregularity" (inside E2)
E6. BusinessProcess "Crew Roster Administration" (inside E2)
E7. BusinessProcess "Disruption Management"
E8. Artifact "Crew Rotations"
E9. BusinessEvent "Major Disruption" (inside E7)
E10. BusinessProcess "Proactive Irregularity Handling" (inside E7)
E11. AndJunction "Junction" (inside E7)
E12. Artifact "Crew Rosters"
E13. OrJunction "Junction" (inside E7)
E14. Artifact "Aircraft Rotations"
E15. BusinessProcess "Schedule & Fleet Recovery" (inside E7)
E16. BusinessEvent "Day Of Operation" (inside E7)
E17. BusinessProcess "Ad-hoc Irregularity Handling" (inside E7)
E18. BusinessProcess "Crew Recovery" (inside E7)
E19. AndJunction "Junction" (inside E7)

Relationships:
R1. Triggering from E3 to E4
R2. Triggering from E6 to E4 "[Pairing Change Necessary?]"
R3. Triggering from E4 to E6
R4. Triggering from E5 to E6
R5. Access with accessType=Read from E7 to E8
R6. Access with accessType=Read from E7 to E12
R7. Access with accessType=Read from E7 to E14
R8. Triggering from E9 to E10 "[day before day of Operation]"
R9. Triggering from E9 to E19 "[day of Operations]"
R10. Triggering from E16 to E19
R11. Triggering from E10 to E11
R12. Triggering from E17 to E15
R13. Triggering from E13 to E17 "[Impact Prediction for day of Operation is Not Correct]"
R14. Triggering from E13 to E15
R15. Triggering from E15 to E18
R16. Triggering from E19 to E17
R17. Triggering from E19 to E11
R18. Triggering from E11 to E13
