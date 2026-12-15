Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 20 hubungan.
Judul: Network & Alliances Activity Diagram

Elemen:
E1. Artifact "Network & Fleet Strategy"
E2. Artifact "Historical Sales Statistics"
E3. Artifact "Market Data Report"
E4. Artifact "Joint Venture & Statistics Report"
E5. Artifact "Flight Plan"
E6. BusinessProcess "Network & Fleet Planning Process"
E7. BusinessProcess "Network & Fleet Planning" (di dalam E6)
E8. BusinessProcess "Network Management" (di dalam E6)
E9. BusinessProcess "Network & Fleet Operations" (di dalam E6)
E10. BusinessProcess "Network Data Analysis" (di dalam E6)
E11. BusinessProcess "Scheduling Codeshare" (di dalam E6)
E12. Artifact "Network Requirements"
E13. Artifact "Commercial Partners Doc"
E14. Artifact "O&D Insights Model"
E15. Artifact "Codeshares"
E16. Artifact "Calculated Fleet Sizes"
E17. Artifact "Design Flight Network"
E18. Artifact "Gathered Flight Costs"
E19. Artifact "Alliance & Statistics Report"
E20. Artifact "Optimized Schedule"

Hubungan:
R1. Access dengan accessType=Read dari E7 ke E1
R2. Access dengan accessType=Write dari E7 ke E12
R3. Access dengan accessType=Write dari E7 ke E16
R4. Triggering dari E7 ke E8
R5. Triggering dari E8 ke E9
R6. Access dengan accessType=Read dari E8 ke E2
R7. Access dengan accessType=Write dari E8 ke E13
R8. Access dengan accessType=Write dari E8 ke E17
R9. Triggering dari E9 ke E10
R10. Access dengan accessType=Read dari E9 ke E3
R11. Access dengan accessType=Write dari E9 ke E18
R12. Access dengan accessType=Read dari E9 ke E18
R13. Access dengan accessType=Write dari E9 ke E14
R14. Triggering dari E10 ke E11
R15. Access dengan accessType=Read dari E10 ke E14
R16. Access dengan accessType=Write dari E10 ke E19
R17. Access dengan accessType=Read dari E11 ke E5
R18. Access dengan accessType=Read dari E11 ke E4
R19. Access dengan accessType=Write dari E11 ke E15
R20. Access dengan accessType=Write dari E11 ke E20
