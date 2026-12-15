Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 40 elemen dan 32 hubungan.
Judul: Deployment topology #1

Elemen:
E1. BusinessActor "Competent Authority"
E2. BusinessActor "Member State"
E3. BusinessActor "TOOP Network Management"
E4. BusinessActor "Member State"
E5. BusinessActor "Competent Authority"
E6. ApplicationComponent "eIDAS Node"
E7. ApplicationComponent "eIDAS Node" (di dalam E4)
E8. Node "DC's MS eIDAS Node Server" (di dalam E2)
E9. Node "DP's MS eIDAS Node Server" (di dalam E4)
E10. TechnologyCollaboration "eIDAS Node Service Implementation" (di dalam E8)
E11. TechnologyCollaboration "eIDAS Node Service Implementation" (di dalam E9)
E12. ApplicationComponent "Semantic Service" (di dalam E3)
E13. Node "Semantic Server" (di dalam E3)
E14. ApplicationComponent "Data Consumer System" (di dalam E1)
E15. ApplicationComponent "Data Provider System" (di dalam E5)
E16. ApplicationComponent "TOOP Connector" (di dalam E14)
E17. SystemSoftware "Semantic Service Implementation" (di dalam E13)
E18. ApplicationComponent "TOOP Connector" (di dalam E15)
E19. ApplicationComponent "TOOP Directory"
E20. Node "Data Consumer System" (di dalam E1)
E21. Node "Data Provider System" (di dalam E5)
E22. Node "TOOP Directory Server"
E23. TechnologyCollaboration "TOOP Directory Service Implementation" (di dalam E22)
E24. ApplicationComponent "SMP (DC)" (di dalam E2)
E25. ApplicationComponent "SMP (DP)" (di dalam E4)
E26. Node "SMP Server (DP)" (di dalam E4)
E27. Node "SMP Server (DC)" (di dalam E2)
E28. Node "BDXL Server" (di dalam E3)
E29. SystemSoftware "SMP Service Implementation" (di dalam E26)
E30. SystemSoftware "SMP Service Implementation" (di dalam E27)
E31. TechnologyCollaboration "BDXL Back-end interface" (di dalam E28)
E32. TechnologyCollaboration "BDXL Implementation" (di dalam E3)
E33. ApplicationComponent "BDXL" (di dalam E3)
E34. ApplicationComponent "AS Access Point (DP)" (di dalam E4)
E35. ApplicationComponent "AS Access Point (DC)" (di dalam E2)
E36. Node "DNS Server" (di dalam E3)
E37. Node "Access Point (DP)" (di dalam E4)
E38. Node "Access Point (DC)" (di dalam E2)
E39. SystemSoftware "AS4 Message Service Handler" (di dalam E37)
E40. SystemSoftware "AS4 Message Service Handler" (di dalam E38)

Hubungan:
R1. Realization dari E21 ke E15
R2. Serving dari E9 ke E8
R3. Realization dari E11 ke E7
R4. Serving dari E26 ke E21
R5. Realization dari E26 ke E25
R6. Serving dari E26 ke E20
R7. Serving dari E26 ke E22
R8. Serving dari E37 ke E21
R9. Realization dari E37 ke E34
R10. Serving dari E37 ke E38
R11. Realization dari E13 ke E12
R12. Serving dari E13 ke E21
R13. Serving dari E13 ke E20
R14. Serving dari E36 ke E20
R15. Serving dari E36 ke E21
R16. Serving dari E28 ke E27
R17. Serving dari E28 ke E26
R18. Flow dari E28 ke E36
R19. Composition dari E32 ke E28
R20. Composition dari E32 ke E36
R21. Realization dari E32 ke E33
R22. Realization dari E38 ke E35
R23. Serving dari E38 ke E37
R24. Serving dari E38 ke E20
R25. Realization dari E27 ke E24
R26. Serving dari E27 ke E20
R27. Serving dari E27 ke E21
R28. Serving dari E8 ke E20
R29. Realization dari E10 ke E6
R30. Realization dari E20 ke E14
R31. Realization dari E22 ke E19
R32. Serving dari E22 ke E20
