Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 25 elemen dan 25 hubungan.
Judul: Default View

Elemen:
E1. ApplicationComponent "e-Biz Client"
E2. ApplicationComponent "e-Biz Server"
E3. ApplicationComponent "Business Rules"
E4. Artifact "e-Biz Client Application (Artificat)"
E5. Artifact "e-Biz Server (Artifact)"
E6. TechnologyService "DB2 (Technology Service)"
E7. Artifact "Business Rules (Artificat)"
E8. Node "Windows Client"
E9. Node "[svr001] e-Biz Server"
E10. Node "[MF]"
E11. Node "[svr002] ILOG Server"
E12. SystemSoftware "Windows (System Software)" (di dalam E8)
E13. SystemSoftware "[svr001] IIS Web Server (System Software)" (di dalam E9)
E14. SystemSoftware "[MF] DB2 (System Software))" (di dalam E10)
E15. SystemSoftware "[svr002] ILOG (System Software)" (di dalam E11)
E16. SystemSoftware "[svr001] Windows Server (System Software)" (di dalam E9)
E17. SystemSoftware "[svr002] Windows Server (System Software)" (di dalam E11)
E18. Device "Desktop PC (Device)" (di dalam E8)
E19. Device "[svr001] x86 (Device)" (di dalam E9)
E20. SystemSoftware "[MF] z/OS (System Software)" (di dalam E10)
E21. Device "[MF] (Device)" (di dalam E10)
E22. Device "[svr002] x86 (Device)" (di dalam E11)
E23. Label "The branches are connected through a mix of lines with different capacities (SDSL, Fiber, etc.)"
E24. CommunicationNetwork "Branches WAN"
E25. CommunicationNetwork "Datacenter LAN"

Hubungan:
R1. Serving dari E2 ke E1
R2. Serving dari E3 ke E2
R3. Association dari E9 ke E25
R4. Assignment dari E9 ke E5
R5. Serving dari E16 ke E13
R6. Assignment dari E19 ke E13
R7. Assignment dari E19 ke E16
R8. Association dari E10 ke E25
R9. Realization dari E10 ke E6
R10. Serving dari E20 ke E14
R11. Assignment dari E21 ke E14
R12. Assignment dari E21 ke E20
R13. Assignment dari E8 ke E4
R14. Assignment dari E18 ke E12
R15. Association dari E11 ke E25
R16. Assignment dari E11 ke E7
R17. Assignment dari E22 ke E15
R18. Assignment dari E22 ke E17
R19. Serving dari E17 ke E15
R20. Association dari E24 ke E8
R21. Association dari E24 ke E25
R22. Realization dari E4 ke E1
R23. Realization dari E5 ke E2
R24. Serving dari E6 ke E2
R25. Realization dari E7 ke E3
