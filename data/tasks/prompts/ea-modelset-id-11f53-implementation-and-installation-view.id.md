Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 9 hubungan.
Judul: Implementation and Installation View

Elemen:
E1. ApplicationComponent "Financial Application"
E2. ApplicationComponent "Bank System"
E3. Node "Unix Server Farm"
E4. SystemSoftware "Financial Software" (di dalam E3)
E5. Device "BIBIT Server"
E6. Node "Firewall"
E7. Node "Firewall"
E8. CommunicationNetwork "LAN"
E9. CommunicationNetwork "BIBIT"
E10. CommunicationNetwork "LAN"
E11. Device "NAS File Server"

Hubungan:
R1. Association dari E7 ke E10
R2. Association dari E3 ke E8
R3. Realization dari E4 ke E1
R4. Association dari E10 ke E5
R5. Realization dari E5 ke E2
R6. Association dari E8 ke E11
R7. Association dari E8 ke E6
R8. Association dari E9 ke E7
R9. Association dari E6 ke E9
