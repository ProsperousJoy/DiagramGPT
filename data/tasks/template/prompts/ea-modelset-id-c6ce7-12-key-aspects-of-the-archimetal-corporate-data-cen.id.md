Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 18 elemen dan 7 hubungan.
Judul: 12 Key Aspects of the ArchiMetal Corporate Data Center Infrastructure

Elemen:
E1. TechnologyService "Database Service"
E2. TechnologyService "Language Service"
E3. TechnologyService "Messaging Service"
E4. TechnologyService "Network Service"
E5. Node "Mainframe"
E6. Node "Distributed Servers"
E7. TechnologyFunction "Authentication & Authorization"
E8. Node "Partition 1" (di dalam E5)
E9. Node "Partition 2" (di dalam E5)
E10. SystemSoftware "DBMS - Distributed Servers" (di dalam E6)
E11. SystemSoftware "DBMS - Partition 2" (di dalam E9)
E12. SystemSoftware "DBMS - Partition 1" (di dalam E8)
E13. SystemSoftware "Operating System - Distribution System" (di dalam E6)
E14. CommunicationNetwork "LAN"
E15. SystemSoftware "Message Queue - Partition 1" (di dalam E8)
E16. SystemSoftware "Message Queue - Partition 2" (di dalam E9)
E17. Device "Hardware Device - Partition 1" (di dalam E8)
E18. Device "Hardware Device - Partition 2" (di dalam E9)

Hubungan:
R1. Association dari E14 ke E5
R2. Association dari E14 ke E6
R3. Realization dari E5 ke E3
R4. Realization dari E5 ke E2
R5. Realization dari E5 ke E1
R6. Assignment dari E6 ke E7
R7. Realization dari E7 ke E4
