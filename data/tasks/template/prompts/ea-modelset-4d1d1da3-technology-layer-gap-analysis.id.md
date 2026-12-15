Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 23 elemen dan 18 hubungan.
Judul: Technology Layer Gap Analysis

Elemen:
E1. Plateau "Baseline Technolgy Layer"
E2. Node "Mainframe" (di dalam E1)
E3. SystemSoftware "Application Server" (di dalam E2)
E4. SystemSoftware "File Server" (di dalam E2)
E5. SystemSoftware "DBMS" (di dalam E2)
E6. WorkPackage "Cloud Implementation Project"
E7. WorkPackage "Decide cloud provider" (di dalam E6)
E8. WorkPackage "Decide backup appliance" (di dalam E6)
E9. WorkPackage "Decide security appliance" (di dalam E6)
E10. Gap "Technology Layer Gap: Baseline - Target"
E11. Deliverable "Commvault" (di dalam E6)
E12. Deliverable "Cisco ISE" (di dalam E6)
E13. Deliverable "Amazon EWS" (di dalam E6)
E14. Plateau "Target Technolgy Layer"
E15. Device "Commvault Backup" (di dalam E14)
E16. CommunicationNetwork "LAN" (di dalam E14)
E17. Device "Cisco Identity Service Engine" (di dalam E14)
E18. Node "Cloud" (di dalam E14)
E19. Node "DBMS VM" (di dalam E18)
E20. Node "Application Server VM" (di dalam E18)
E21. Node "Storage" (di dalam E18)
E22. Node "File Server VM" (di dalam E18)
E23. Node "DMS VM" (di dalam E18)

Hubungan:
R1. Realization dari E7 ke E13
R2. Triggering dari E7 ke E8
R3. Realization dari E13 ke E18
R4. Realization dari E8 ke E11
R5. Triggering dari E8 ke E9
R6. Realization dari E9 ke E12
R7. Realization dari E11 ke E15
R8. Realization dari E12 ke E17
R9. Association dari E10 ke E1
R10. Association dari E10 ke E14
R11. Association dari E1 ke E6
R12. Association dari E3 ke E5
R13. Association dari E4 ke E3
R14. Association dari E15 ke E18
R15. Association dari E15 ke E16
R16. Aggregation dari E16 ke E18
R17. Association dari E17 ke E16
R18. Association dari E17 ke E18
