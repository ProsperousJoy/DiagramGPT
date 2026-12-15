Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 35 elemen dan 28 hubungan.
Judul: Deployment topology #1

Elemen:
E1. Location "DC's Member State"
E2. Location "Central"
E3. Location "DP's Member State"
E4. Node "DP's MS eIDAS Node Server" (di dalam E3)
E5. Node "DC's MS eIDAS Node Server" (di dalam E1)
E6. ApplicationComponent "eIDAS Node" (di dalam E3)
E7. ApplicationComponent "eIDAS Node" (di dalam E1)
E8. TechnologyCollaboration "eIDAS Node Service Implementation" (di dalam E4)
E9. TechnologyCollaboration "eIDAS Node Service Implementation" (di dalam E5)
E10. ApplicationComponent "Semantic Mapping Service" (di dalam E2)
E11. Node "Semantic Server" (di dalam E2)
E12. ApplicationComponent "Data Consumer System" (di dalam E1)
E13. ApplicationComponent "Data Provider System" (di dalam E3)
E14. SystemSoftware "Semantic Service Implementation" (di dalam E11)
E15. ApplicationComponent "TOOP Connector" (di dalam E12)
E16. ApplicationComponent "TOOP Directory" (di dalam E2)
E17. Node "Data Consumer System" (di dalam E1)
E18. Node "Data Provider System" (di dalam E3)
E19. Node "TOOP Directory Server" (di dalam E2)
E20. TechnologyCollaboration "TOOP Directory Service Implementation" (di dalam E19)
E21. ApplicationComponent "SMP (DP)" (di dalam E3)
E22. ApplicationComponent "SMP (DC)" (di dalam E1)
E23. Node "SMP Server (DP)" (di dalam E3)
E24. Node "SMP Server (DC)" (di dalam E1)
E25. Node "BDXL Server" (di dalam E2)
E26. SystemSoftware "SMP Service Implementation" (di dalam E23)
E27. SystemSoftware "SMP Service Implementation" (di dalam E24)
E28. TechnologyCollaboration "BDXL Back-end interface" (di dalam E25)
E29. Node "DNS Server" (di dalam E2)
E30. ApplicationComponent "AS Access Point (DP)" (di dalam E3)
E31. ApplicationComponent "AS Access Point (DC)" (di dalam E1)
E32. Node "Access Point (DP)" (di dalam E3)
E33. Node "Access Point (DC)" (di dalam E1)
E34. SystemSoftware "AS4 Message Service Handler" (di dalam E32)
E35. SystemSoftware "AS4 Message Service Handler" (di dalam E33)

Hubungan:
R1. Serving dari E4 ke E5
R2. Realization dari E8 ke E6
R3. Realization dari E18 ke E13
R4. Serving dari E23 ke E19
R5. Serving dari E23 ke E18
R6. Serving dari E23 ke E17
R7. Realization dari E23 ke E21
R8. Serving dari E32 ke E18
R9. Serving dari E32 ke E33
R10. Realization dari E32 ke E30
R11. Serving dari E29 ke E18
R12. Serving dari E29 ke E17
R13. Flow dari E25 ke E29
R14. Serving dari E25 ke E23
R15. Serving dari E25 ke E24
R16. Serving dari E19 ke E17
R17. Realization dari E19 ke E16
R18. Serving dari E11 ke E18
R19. Serving dari E11 ke E17
R20. Realization dari E11 ke E10
R21. Serving dari E24 ke E17
R22. Realization dari E24 ke E22
R23. Realization dari E17 ke E12
R24. Serving dari E33 ke E32
R25. Serving dari E33 ke E17
R26. Realization dari E33 ke E31
R27. Serving dari E5 ke E17
R28. Realization dari E9 ke E7
