Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 19 elemen dan 9 hubungan.
Judul: Technical Infrastructure View

Elemen:
E1. TechnologyService "Database Service"
E2. TechnologyService "File Service"
E3. TechnologyService "Network Service"
E4. Container "Archisurance"
E5. Device "NAS File Server" (di dalam E4)
E6. Node "Mainframe" (di dalam E4)
E7. Container "Intermediary"
E8. SystemSoftware "CICS" (di dalam E6)
E9. Node "Firewall" (di dalam E4)
E10. Node "Firewall" (di dalam E7)
E11. Device "Admin Server" (di dalam E7)
E12. CommunicationNetwork "LAN" (di dalam E4)
E13. CommunicationNetwork "LAN" (di dalam E7)
E14. CommunicationNetwork "BIBIT"
E15. SystemSoftware "DBMS" (di dalam E6)
E16. SystemSoftware "Message Queing" (di dalam E6)
E17. Node "Unix Server Farm" (di dalam E4)
E18. Device "Unix Server" (di dalam E17)
E19. Device "Unix Server" (di dalam E17)

Hubungan:
R1. Association dari E14 ke E10
R2. Association dari E10 ke E13
R3. Association dari E13 ke E11
R4. Association dari E12 ke E9
R5. Realization dari E6 ke E1
R6. Association dari E6 ke E12
R7. Realization dari E5 ke E2
R8. Realization dari E9 ke E3
R9. Association dari E9 ke E14
