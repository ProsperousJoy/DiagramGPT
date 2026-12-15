Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 26 elements and 27 relationships.
Title: Flight Ops In-Flight Activity Diagram

Elements:
E1. Artifact "Configuration Derivation List"
E2. Artifact "Minimum Equipment List"
E3. Artifact "ATC Route Clearance"
E4. Artifact "Load Sheet UMC"
E5. Artifact "Briefing Package"
E6. Artifact "Checklists"
E7. Artifact "Load Sheet"
E8. Artifact "PNL"
E9. BusinessProcess "Flight Crew Process"
E10. BusinessProcess "Flight Crew Check-in" (inside E9)
E11. BusinessProcess "Pre-Flight" (inside E9)
E12. BusinessProcess "Pre-Departure" (inside E9)
E13. BusinessProcess "Gate Departure" (inside E9)
E14. BusinessProcess "In Motion" (inside E9)
E15. BusinessProcess "Taxi-Out" (inside E14)
E16. BusinessProcess "Take-Off" (inside E14)
E17. BusinessProcess "Terminal Area Departure" (inside E14)
E18. BusinessProcess "Climb" (inside E14)
E19. BusinessProcess "Cruise" (inside E14)
E20. BusinessProcess "Descent" (inside E14)
E21. BusinessProcess "Terminal Area Arrival" (inside E14)
E22. BusinessProcess "Final Approach" (inside E14)
E23. BusinessProcess "Landing and Rollout" (inside E14)
E24. BusinessProcess "Taxi-in" (inside E14)
E25. BusinessProcess "Parking" (inside E14)
E26. BusinessProcess "Post-Flight" (inside E9)

Relationships:
R1. Triggering from E10 to E11
R2. Triggering from E11 to E12
R3. Access with accessType=Read from E11 to E6
R4. Access with accessType=Read from E11 to E8
R5. Access with accessType=Read from E11 to E5
R6. Access with accessType=Read from E11 to E1
R7. Access with accessType=Read from E11 to E2
R8. Triggering from E12 to E13
R9. Access with accessType=Read from E12 to E6
R10. Access with accessType=Write from E12 to E7
R11. Access with accessType=Read from E12 to E7
R12. Access with accessType=Read from E12 to E3
R13. Triggering from E13 to E14
R14. Access with accessType=Write from E26 to E7
R15. Triggering from E14 to E26
R16. Access with accessType=Read from E14 to E6
R17. Triggering from E15 to E16
R18. Access with accessType=Read from E15 to E4
R19. Triggering from E16 to E17
R20. Triggering from E17 to E18
R21. Triggering from E18 to E19
R22. Triggering from E19 to E20
R23. Triggering from E20 to E21
R24. Triggering from E21 to E22
R25. Triggering from E22 to E23
R26. Triggering from E23 to E24
R27. Triggering from E24 to E25
