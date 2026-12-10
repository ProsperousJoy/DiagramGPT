Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 40 elemen dan 30 hubungan.
Judul: Deployment topology #2

Elemen:
E1. BusinessActor "Member State"
E2. BusinessActor "TOOP Network Management"
E3. BusinessActor "Member State"
E4. BusinessActor "Competent Authority"
E5. ApplicationComponent "eIDAS Node" (di dalam E1)
E6. ApplicationComponent "eIDAS Node" (di dalam E3)
E7. Node "DC's MS eIDAS Node Server" (di dalam E1)
E8. Node "DP's MS eIDAS Node Server" (di dalam E3)
E9. TechnologyCollaboration "eIDAS Node Service Implementation" (di dalam E7)
E10. TechnologyCollaboration "eIDAS Node Service Implementation" (di dalam E8)
E11. ApplicationComponent "Semantic Service" (di dalam E2)
E12. Node "Semantic Server" (di dalam E2)
E13. ApplicationComponent "Data Provider System" (di dalam E4)
E14. SystemSoftware "Semantic Service Implementation" (di dalam E12)
E15. ApplicationComponent "TOOP Connector" (di dalam E13)
E16. BusinessActor "Competent Authority"
E17. ApplicationComponent "Data Consumer System" (di dalam E16)
E18. ApplicationComponent "TOOP Directory"
E19. ApplicationComponent "TOOP Connector" (di dalam E17)
E20. Node "Data Provider System" (di dalam E4)
E21. Node "TOOP Directory Server"
E22. TechnologyCollaboration "TOOP Directory Service Implementation" (di dalam E21)
E23. Node "Data Consumer System" (di dalam E16)
E24. ApplicationComponent "SMP (DC)" (di dalam E16)
E25. ApplicationComponent "SMP (DP)" (di dalam E3)
E26. Node "SMP Server (DP)" (di dalam E3)
E27. Node "SMP Server (DC)" (di dalam E16)
E28. Node "BDXL Server" (di dalam E2)
E29. SystemSoftware "SMP Service Implementation" (di dalam E26)
E30. SystemSoftware "SMP Service Implementation" (di dalam E27)
E31. TechnologyCollaboration "BDXL Back-end interface" (di dalam E28)
E32. TechnologyCollaboration "BDXL Implementation" (di dalam E2)
E33. ApplicationComponent "BDXL" (di dalam E2)
E34. ApplicationComponent "AS Access Point (DC)" (di dalam E16)
E35. ApplicationComponent "AS Access Point (DP)" (di dalam E3)
E36. Node "DNS Server" (di dalam E2)
E37. Node "Access Point (DP)" (di dalam E3)
E38. Node "Access Point (DC)" (di dalam E16)
E39. SystemSoftware "AS4 Message Service Handler" (di dalam E37)
E40. SystemSoftware "AS4 Message Service Handler" (di dalam E38)

Hubungan:
R1. Serving dari E7 ke E23
R2. Realization dari E9 ke E5
R3. Realization dari E23 ke E17
R4. Realization dari E27 ke E24
R5. Serving dari E27 ke E23
R6. Realization dari E38 ke E34
R7. Serving dari E38 ke E23
R8. Serving dari E38 ke E37
R9. Realization dari E20 ke E13
R10. Serving dari E8 ke E7
R11. Realization dari E10 ke E6
R12. Serving dari E26 ke E20
R13. Realization dari E26 ke E25
R14. Serving dari E26 ke E21
R15. Realization dari E37 ke E35
R16. Serving dari E37 ke E20
R17. Serving dari E37 ke E38
R18. Realization dari E12 ke E11
R19. Serving dari E12 ke E20
R20. Serving dari E12 ke E23
R21. Serving dari E36 ke E20
R22. Serving dari E36 ke E23
R23. Flow dari E28 ke E36
R24. Serving dari E28 ke E26
R25. Serving dari E28 ke E27
R26. Realization dari E32 ke E33
R27. Composition dari E32 ke E28
R28. Composition dari E32 ke E36
R29. Realization dari E21 ke E18
R30. Serving dari E21 ke E23
