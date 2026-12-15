Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 42 elemen dan 31 hubungan.
Judul: Deployment topology #3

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
E13. BusinessActor "National OOP Layer Provider"
E14. ApplicationComponent "Data Provider System" (di dalam E4)
E15. SystemSoftware "Semantic Service Implementation" (di dalam E12)
E16. ApplicationComponent "TOOP Connector" (di dalam E13)
E17. BusinessActor "Competent Authority"
E18. ApplicationComponent "Data Consumer System" (di dalam E17)
E19. ApplicationComponent "TOOP Directory"
E20. Node "National OOP Layer System" (di dalam E13)
E21. ApplicationComponent "TOOP Connector" (di dalam E18)
E22. Node "Data Provider System" (di dalam E4)
E23. Node "TOOP Directory Server"
E24. TechnologyCollaboration "TOOP Directory Service Implementation" (di dalam E23)
E25. Node "Data Consumer System" (di dalam E17)
E26. ApplicationComponent "SMP (DC)" (di dalam E17)
E27. ApplicationComponent "SMP (DP)" (di dalam E13)
E28. Node "SMP Server (DC)" (di dalam E17)
E29. Node "BDXL Server" (di dalam E2)
E30. SystemSoftware "SMP Service Implementation" (di dalam E28)
E31. Node "SMP Server (DP)" (di dalam E13)
E32. TechnologyCollaboration "BDXL Back-end interface" (di dalam E29)
E33. SystemSoftware "SMP Service Implementation" (di dalam E31)
E34. TechnologyCollaboration "BDXL Implementation" (di dalam E2)
E35. ApplicationComponent "BDXL" (di dalam E2)
E36. ApplicationComponent "AS Access Point (DC)" (di dalam E17)
E37. ApplicationComponent "AS Access Point (DP)" (di dalam E13)
E38. Node "DNS Server" (di dalam E2)
E39. Node "Access Point (DP)" (di dalam E13)
E40. Node "Access Point (DC)" (di dalam E17)
E41. SystemSoftware "AS4 Message Service Handler" (di dalam E39)
E42. SystemSoftware "AS4 Message Service Handler" (di dalam E40)

Hubungan:
R1. Serving dari E7 ke E25
R2. Realization dari E9 ke E5
R3. Realization dari E25 ke E18
R4. Realization dari E28 ke E26
R5. Serving dari E28 ke E25
R6. Realization dari E40 ke E36
R7. Serving dari E40 ke E25
R8. Serving dari E40 ke E39
R9. Realization dari E22 ke E14
R10. Serving dari E8 ke E7
R11. Realization dari E10 ke E6
R12. Realization dari E12 ke E11
R13. Serving dari E12 ke E25
R14. Serving dari E12 ke E20
R15. Serving dari E38 ke E25
R16. Flow dari E29 ke E38
R17. Serving dari E29 ke E31
R18. Serving dari E29 ke E28
R19. Realization dari E34 ke E35
R20. Composition dari E34 ke E29
R21. Composition dari E34 ke E38
R22. Realization dari E23 ke E19
R23. Serving dari E23 ke E25
R24. Realization dari E20 ke E16
R25. Serving dari E20 ke E22
R26. Realization dari E31 ke E27
R27. Serving dari E31 ke E23
R28. Serving dari E31 ke E20
R29. Realization dari E39 ke E37
R30. Serving dari E39 ke E40
R31. Serving dari E39 ke E20
