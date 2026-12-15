Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 31 elements and 29 relationships.
Title: Flight Ops Pre-Flight Activity Diagram

Elements:
E1. BusinessRole "Crew Manager"
E2. BusinessProcess "Crew Pairing" (inside E1)
E3. BusinessProcess "Crew Rostering" (inside E1)
E4. BusinessProcess "Crew Roster Publication" (inside E1)
E5. BusinessProcess "Crew Tracking" (inside E1)
E6. Artifact "Aircraft Rotations"
E7. Artifact "Crew Rotations"
E8. Artifact "Crew Rosters"
E9. BusinessProcess "Disruption Management"
E10. Grouping "Operations Control Phase"
E11. Grouping "Planning Phase"
E12. Artifact "Flight Plan"
E13. BusinessEvent "2 days Before day of Operation" (inside E10)
E14. BusinessEvent "1 day Before day of Operation" (inside E10)
E15. BusinessEvent "3 days Before day of Operation" (inside E11)
E16. BusinessEvent "9 Weeks Before day of Operation" (inside E11)
E17. BusinessEvent "End of Month" (inside E11)
E18. BusinessEvent "8 Weeks Before Day of Operation" (inside E11)
E19. BusinessEvent "4 Weeks Before Day Of Operation" (inside E11)
E20. AndJunction "Junction"
E21. BusinessRole "Fleet Manager"
E22. BusinessProcess "Preparing the day of Operation" (inside E21)
E23. BusinessProcess "Long-term Maintenance Planning" (inside E21)
E24. BusinessProcess "Ops Control Period Preparation" (inside E21)
E25. BusinessProcess "Aircraft Rotation Refinement" (inside E21)
E26. BusinessProcess "Short-term Maintenance Planning and Tracking" (inside E21)
E27. BusinessProcess "Fleet Assignment" (inside E21)
E28. BusinessProcess "Tail Assignment" (inside E21)
E29. BusinessProcess "Fuel Optimization" (inside E22)
E30. BusinessProcess "Crew Convenience Improvement" (inside E22)
E31. BusinessProcess "Station Break Elimination" (inside E22)

Relationships:
R1. Triggering from E13 to E25
R2. Triggering from E13 to E5
R3. Triggering from E14 to E20
R4. Access with accessType=Write from E2 to E7
R5. Access with accessType=Read from E2 to E6
R6. Access with accessType=Read from E4 to E8
R7. Access with accessType=Read from E3 to E7
R8. Access with accessType=Write from E3 to E8
R9. Access with accessType=Write from E27 to E6
R10. Access with accessType=ReadWrite from E28 to E6
R11. Triggering from E28 to E23
R12. Access with accessType=ReadWrite from E23 to E6
R13. Triggering from E26 to E24
R14. Access with accessType=ReadWrite from E26 to E6
R15. Access with accessType=ReadWrite from E24 to E6
R16. Access with accessType=ReadWrite from E25 to E6
R17. Access with accessType=Write from E22 to E12
R18. Access with accessType=ReadWrite from E22 to E6
R19. Triggering from E29 to E30
R20. Triggering from E30 to E31
R21. Access with accessType=Write from E9 to E12
R22. Triggering from E20 to E22
R23. Triggering from E20 to E9
R24. Triggering from E16 to E27
R25. Triggering from E18 to E2
R26. Triggering from E19 to E3
R27. Triggering from E19 to E28
R28. Triggering from E17 to E4
R29. Triggering from E15 to E26
