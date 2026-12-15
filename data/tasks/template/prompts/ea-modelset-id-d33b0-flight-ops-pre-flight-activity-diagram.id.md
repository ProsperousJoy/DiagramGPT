Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 31 elemen dan 29 hubungan.
Judul: Flight Ops Pre-Flight Activity Diagram

Elemen:
E1. BusinessRole "Crew Manager"
E2. BusinessProcess "Crew Pairing" (di dalam E1)
E3. BusinessProcess "Crew Rostering" (di dalam E1)
E4. BusinessProcess "Crew Roster Publication" (di dalam E1)
E5. BusinessProcess "Crew Tracking" (di dalam E1)
E6. Artifact "Aircraft Rotations"
E7. Artifact "Crew Rotations"
E8. Artifact "Crew Rosters"
E9. BusinessProcess "Disruption Management"
E10. Grouping "Operations Control Phase"
E11. Grouping "Planning Phase"
E12. Artifact "Flight Plan"
E13. BusinessEvent "2 days Before day of Operation" (di dalam E10)
E14. BusinessEvent "1 day Before day of Operation" (di dalam E10)
E15. BusinessEvent "3 days Before day of Operation" (di dalam E11)
E16. BusinessEvent "9 Weeks Before day of Operation" (di dalam E11)
E17. BusinessEvent "End of Month" (di dalam E11)
E18. BusinessEvent "8 Weeks Before Day of Operation" (di dalam E11)
E19. BusinessEvent "4 Weeks Before Day Of Operation" (di dalam E11)
E20. AndJunction "Junction"
E21. BusinessRole "Fleet Manager"
E22. BusinessProcess "Preparing the day of Operation" (di dalam E21)
E23. BusinessProcess "Long-term Maintenance Planning" (di dalam E21)
E24. BusinessProcess "Ops Control Period Preparation" (di dalam E21)
E25. BusinessProcess "Aircraft Rotation Refinement" (di dalam E21)
E26. BusinessProcess "Short-term Maintenance Planning and Tracking" (di dalam E21)
E27. BusinessProcess "Fleet Assignment" (di dalam E21)
E28. BusinessProcess "Tail Assignment" (di dalam E21)
E29. BusinessProcess "Fuel Optimization" (di dalam E22)
E30. BusinessProcess "Crew Convenience Improvement" (di dalam E22)
E31. BusinessProcess "Station Break Elimination" (di dalam E22)

Hubungan:
R1. Triggering dari E13 ke E25
R2. Triggering dari E13 ke E5
R3. Triggering dari E14 ke E20
R4. Access dengan accessType=Write dari E2 ke E7
R5. Access dengan accessType=Read dari E2 ke E6
R6. Access dengan accessType=Read dari E4 ke E8
R7. Access dengan accessType=Read dari E3 ke E7
R8. Access dengan accessType=Write dari E3 ke E8
R9. Access dengan accessType=Write dari E27 ke E6
R10. Access dengan accessType=ReadWrite dari E28 ke E6
R11. Triggering dari E28 ke E23
R12. Access dengan accessType=ReadWrite dari E23 ke E6
R13. Triggering dari E26 ke E24
R14. Access dengan accessType=ReadWrite dari E26 ke E6
R15. Access dengan accessType=ReadWrite dari E24 ke E6
R16. Access dengan accessType=ReadWrite dari E25 ke E6
R17. Access dengan accessType=Write dari E22 ke E12
R18. Access dengan accessType=ReadWrite dari E22 ke E6
R19. Triggering dari E29 ke E30
R20. Triggering dari E30 ke E31
R21. Access dengan accessType=Write dari E9 ke E12
R22. Triggering dari E20 ke E22
R23. Triggering dari E20 ke E9
R24. Triggering dari E16 ke E27
R25. Triggering dari E18 ke E2
R26. Triggering dari E19 ke E3
R27. Triggering dari E19 ke E28
R28. Triggering dari E17 ke E4
R29. Triggering dari E15 ke E26
