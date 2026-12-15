Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 19 elemen dan 18 hubungan.
Judul: Flight Ops Pre-Flight Activity Drilldown Diagram

Elemen:
E1. BusinessRole "Crew Manager"
E2. BusinessProcess "Crew Tracking" (di dalam E1)
E3. BusinessEvent "Schedule Irregularity" (di dalam E2)
E4. BusinessProcess "Crew Pairing Maintenance" (di dalam E2)
E5. BusinessEvent "Crew Member Irregularity" (di dalam E2)
E6. BusinessProcess "Crew Roster Administration" (di dalam E2)
E7. BusinessProcess "Disruption Management"
E8. Artifact "Crew Rotations"
E9. BusinessEvent "Major Disruption" (di dalam E7)
E10. BusinessProcess "Proactive Irregularity Handling" (di dalam E7)
E11. AndJunction "Junction" (di dalam E7)
E12. Artifact "Crew Rosters"
E13. OrJunction "Junction" (di dalam E7)
E14. Artifact "Aircraft Rotations"
E15. BusinessProcess "Schedule & Fleet Recovery" (di dalam E7)
E16. BusinessEvent "Day Of Operation" (di dalam E7)
E17. BusinessProcess "Ad-hoc Irregularity Handling" (di dalam E7)
E18. BusinessProcess "Crew Recovery" (di dalam E7)
E19. AndJunction "Junction" (di dalam E7)

Hubungan:
R1. Triggering dari E3 ke E4
R2. Triggering dari E6 ke E4 "[Pairing Change Necessary?]"
R3. Triggering dari E4 ke E6
R4. Triggering dari E5 ke E6
R5. Access dengan accessType=Read dari E7 ke E8
R6. Access dengan accessType=Read dari E7 ke E12
R7. Access dengan accessType=Read dari E7 ke E14
R8. Triggering dari E9 ke E10 "[day before day of Operation]"
R9. Triggering dari E9 ke E19 "[day of Operations]"
R10. Triggering dari E16 ke E19
R11. Triggering dari E10 ke E11
R12. Triggering dari E17 ke E15
R13. Triggering dari E13 ke E17 "[Impact Prediction for day of Operation is Not Correct]"
R14. Triggering dari E13 ke E15
R15. Triggering dari E15 ke E18
R16. Triggering dari E19 ke E17
R17. Triggering dari E19 ke E11
R18. Triggering dari E11 ke E13
