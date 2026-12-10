Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 7 hubungan.
Judul: Infrastructure view

Elemen:
E1. TechnologyService "Database service"
E2. TechnologyService "Language service"
E3. TechnologyService "Messaging service"
E4. TechnologyService "Network service"
E5. Node "Mainframe"
E6. TechnologyFunction "Authentication & Authorization"
E7. Node "Distributed Servers"
E8. Node "Partition 1" (di dalam E5)
E9. Node "Partition 2" (di dalam E5)
E10. SystemSoftware "DBMS" (di dalam E9)
E11. CommunicationNetwork "LAN"
E12. SystemSoftware "Message Queuing" (di dalam E9)
E13. SystemSoftware "Operating system" (di dalam E7)
E14. Device "Hardware device" (di dalam E9)

Hubungan:
R1. Realization dari E5 ke E1
R2. Realization dari E5 ke E2
R3. Realization dari E5 ke E3
R4. Association dari E5 ke E11
R5. Association dari E7 ke E11
R6. Assignment dari E7 ke E6
R7. Realization dari E6 ke E4
