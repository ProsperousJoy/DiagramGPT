Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 22 elemen dan 20 hubungan.
Judul: tech-deploy-local

Elemen:
E1. BusinessActor "CA-DC"
E2. BusinessActor "MS-SVC"
E3. BusinessActor "Network Management Agency"
E4. BusinessActor "MS-EST"
E5. BusinessActor "CA-DP"
E6. ApplicationComponent "eIDAS Node" (di dalam E4)
E7. ApplicationComponent "Competent Authority System" (di dalam E5)
E8. ApplicationComponent "TOOP Connector" (di dalam E7)
E9. Node "eIDAS Node Server" (di dalam E4)
E10. ApplicationComponent "Semantic Service" (di dalam E3)
E11. Node "Competent Authority Server" (di dalam E5)
E12. Node "Semantic Server" (di dalam E3)
E13. ApplicationComponent "Participant Directory" (di dalam E3)
E14. Node "Participant Directory Server" (di dalam E3)
E15. ApplicationComponent "SMP" (di dalam E4)
E16. Node "BDXL Server" (di dalam E3)
E17. Node "SMP Server" (di dalam E2)
E18. SystemSoftware "BDXL Impl" (di dalam E3)
E19. ApplicationComponent "BDXL" (di dalam E3)
E20. Node "DNS Server" (di dalam E3)
E21. ApplicationComponent "Access Point" (di dalam E4)
E22. Node "Access Point" (di dalam E4)

Hubungan:
R1. Realization dari E14 ke E13
R2. Serving dari E14 ke E11
R3. Serving dari E16 ke E17
R4. Serving dari E20 ke E11
R5. Composition dari E18 ke E16
R6. Composition dari E18 ke E20
R7. Realization dari E18 ke E19
R8. Realization dari E12 ke E10
R9. Serving dari E12 ke E11
R10. Realization dari E9 ke E6
R11. Serving dari E9 ke E9
R12. Realization dari E17 ke E15
R13. Serving dari E17 ke E14
R14. Serving dari E17 ke E11
R15. Realization dari E22 ke E21
R16. Serving dari E22 ke E22
R17. Serving dari E22 ke E11
R18. Serving dari E9 ke E11
R19. Serving dari E22 ke E22
R20. Realization dari E11 ke E7
