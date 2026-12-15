Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 26 elemen dan 27 hubungan.
Judul: Flight Ops In-Flight Activity Diagram

Elemen:
E1. Artifact "Configuration Derivation List"
E2. Artifact "Minimum Equipment List"
E3. Artifact "ATC Route Clearance"
E4. Artifact "Load Sheet UMC"
E5. Artifact "Briefing Package"
E6. Artifact "Checklists"
E7. Artifact "Load Sheet"
E8. Artifact "PNL"
E9. BusinessProcess "Flight Crew Process"
E10. BusinessProcess "Flight Crew Check-in" (di dalam E9)
E11. BusinessProcess "Pre-Flight" (di dalam E9)
E12. BusinessProcess "Pre-Departure" (di dalam E9)
E13. BusinessProcess "Gate Departure" (di dalam E9)
E14. BusinessProcess "In Motion" (di dalam E9)
E15. BusinessProcess "Taxi-Out" (di dalam E14)
E16. BusinessProcess "Take-Off" (di dalam E14)
E17. BusinessProcess "Terminal Area Departure" (di dalam E14)
E18. BusinessProcess "Climb" (di dalam E14)
E19. BusinessProcess "Cruise" (di dalam E14)
E20. BusinessProcess "Descent" (di dalam E14)
E21. BusinessProcess "Terminal Area Arrival" (di dalam E14)
E22. BusinessProcess "Final Approach" (di dalam E14)
E23. BusinessProcess "Landing and Rollout" (di dalam E14)
E24. BusinessProcess "Taxi-in" (di dalam E14)
E25. BusinessProcess "Parking" (di dalam E14)
E26. BusinessProcess "Post-Flight" (di dalam E9)

Hubungan:
R1. Triggering dari E10 ke E11
R2. Triggering dari E11 ke E12
R3. Access dengan accessType=Read dari E11 ke E6
R4. Access dengan accessType=Read dari E11 ke E8
R5. Access dengan accessType=Read dari E11 ke E5
R6. Access dengan accessType=Read dari E11 ke E1
R7. Access dengan accessType=Read dari E11 ke E2
R8. Triggering dari E12 ke E13
R9. Access dengan accessType=Read dari E12 ke E6
R10. Access dengan accessType=Write dari E12 ke E7
R11. Access dengan accessType=Read dari E12 ke E7
R12. Access dengan accessType=Read dari E12 ke E3
R13. Triggering dari E13 ke E14
R14. Access dengan accessType=Write dari E26 ke E7
R15. Triggering dari E14 ke E26
R16. Access dengan accessType=Read dari E14 ke E6
R17. Triggering dari E15 ke E16
R18. Access dengan accessType=Read dari E15 ke E4
R19. Triggering dari E16 ke E17
R20. Triggering dari E17 ke E18
R21. Triggering dari E18 ke E19
R22. Triggering dari E19 ke E20
R23. Triggering dari E20 ke E21
R24. Triggering dari E21 ke E22
R25. Triggering dari E22 ke E23
R26. Triggering dari E23 ke E24
R27. Triggering dari E24 ke E25
