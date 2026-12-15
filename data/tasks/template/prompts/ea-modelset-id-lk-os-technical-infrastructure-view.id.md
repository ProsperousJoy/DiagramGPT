Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 9 hubungan.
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
E9. Node "Firewall" (di dalam E7)
E10. Device "Admin Server" (di dalam E7)
E11. CommunicationNetwork "LAN" (di dalam E7)
E12. CommunicationNetwork "BIBIT"
E13. SystemSoftware "DBMS" (di dalam E6)
E14. SystemSoftware "Message Queueing" (di dalam E6)
E15. Node "Unix Server Farm" (di dalam E4)
E16. Device "Unix Server" (di dalam E15)

Hubungan:
R1. Association dari E6 ke E11
R2. Realization dari E6 ke E1
R3. Association dari E15 ke E11
R4. Association dari E9 ke E11
R5. Association dari E9 ke E12
R6. Realization dari E9 ke E3
R7. Realization dari E5 ke E2
R8. Association dari E11 ke E5
R9. Association dari E11 ke E10
