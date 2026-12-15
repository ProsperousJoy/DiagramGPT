Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 23 elemen dan 25 hubungan.
Judul: Network overview_JT

Elemen:
E1. Location "Member State"
E2. CommunicationNetwork "Internet"
E3. Location "Member State"
E4. Node "DC's MS eIDAS Node Server" (di dalam E1)
E5. CommunicationNetwork "eIDAS network"
E6. Node "DP's MS eIDAS Node Server" (di dalam E3)
E7. CommunicationNetwork "National Network of DC" (di dalam E1)
E8. CommunicationNetwork "National Network of DP" (di dalam E3)
E9. Node "Data Consumer System" (di dalam E1)
E10. Node "Data Provider System" (di dalam E3)
E11. Node "SMP Server (DC)" (di dalam E1)
E12. Node "SMP Server (DP)" (di dalam E3)
E13. Node "Access Point (DC)" (di dalam E1)
E14. Node "Access Point (DP)" (di dalam E3)
E15. Location "Central"
E16. Node "Semantic Server" (di dalam E15)
E17. Node "Central Trust List Server" (di dalam E15)
E18. Node "DNS Server"
E19. Node "BDXL Server" (di dalam E15)
E20. Node "TOOP Directory Server" (di dalam E15)
E21. Node "DC's MS Trust List Server" (di dalam E1)
E22. Node "DP's MS Trust List Server" (di dalam E3)
E23. CommunicationNetwork "LAN" (di dalam E15)

Hubungan:
R1. Association dari E23 ke E19
R2. Association dari E23 ke E18
R3. Association dari E17 ke E2
R4. Association dari E12 ke E2
R5. Association dari E14 ke E2
R6. Association dari E8 ke E12
R7. Association dari E8 ke E6
R8. Association dari E8 ke E14
R9. Association dari E10 ke E8
R10. Association dari E10 ke E2
R11. Association dari E22 ke E2
R12. Association dari E7 ke E9
R13. Association dari E7 ke E11
R14. Association dari E7 ke E4
R15. Association dari E7 ke E13
R16. Association dari E13 ke E2
R17. Association dari E9 ke E2
R18. Association dari E21 ke E2
R19. Association dari E2 ke E20
R20. Association dari E2 ke E19
R21. Association dari E2 ke E16
R22. Association dari E2 ke E11
R23. Association dari E18 ke E2
R24. Association dari E5 ke E6
R25. Association dari E5 ke E4
