Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 23 elemen dan 25 hubungan.
Judul: Network overview

Elemen:
E1. Location "DC's Member State"
E2. Location "DP's Member State"
E3. Node "DC's MS eIDAS Node Server" (di dalam E1)
E4. CommunicationNetwork "eIDAS network"
E5. Node "DP's MS eIDAS Node Server" (di dalam E2)
E6. CommunicationNetwork "National Network of DC" (di dalam E1)
E7. CommunicationNetwork "National Network of DP" (di dalam E2)
E8. Node "Data Consumer System" (di dalam E1)
E9. Node "Data Provider System" (di dalam E2)
E10. Node "SMP Server (DC)" (di dalam E1)
E11. Node "SMP Server (DP)" (di dalam E2)
E12. CommunicationNetwork "Internet"
E13. Node "Access Point (DC)" (di dalam E1)
E14. Node "Access Point (DP)" (di dalam E2)
E15. Location "Central"
E16. Node "Semantic Server" (di dalam E15)
E17. Node "Central Trust List Server" (di dalam E15)
E18. Node "DNS Server"
E19. Node "BDXL Server" (di dalam E15)
E20. Node "TOOP Directory Server" (di dalam E15)
E21. Node "Member State Trust List Server" (di dalam E1)
E22. Node "Member State Trust List Server (copy)" (di dalam E2)
E23. CommunicationNetwork "LAN" (di dalam E15)

Hubungan:
R1. Association dari E23 ke E19
R2. Association dari E23 ke E18
R3. Association dari E17 ke E12
R4. Association dari E11 ke E12
R5. Association dari E14 ke E12
R6. Association dari E7 ke E11
R7. Association dari E7 ke E5
R8. Association dari E7 ke E14
R9. Association dari E9 ke E7
R10. Association dari E9 ke E12
R11. Association dari E22 ke E12
R12. Association dari E6 ke E8
R13. Association dari E6 ke E10
R14. Association dari E6 ke E3
R15. Association dari E6 ke E13
R16. Association dari E13 ke E12
R17. Association dari E8 ke E12
R18. Association dari E21 ke E12
R19. Association dari E12 ke E20
R20. Association dari E12 ke E19
R21. Association dari E12 ke E16
R22. Association dari E12 ke E10
R23. Association dari E18 ke E12
R24. Association dari E4 ke E5
R25. Association dari E4 ke E3
