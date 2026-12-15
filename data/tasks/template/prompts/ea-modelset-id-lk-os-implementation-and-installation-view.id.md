Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 7 hubungan.
Judul: Implementation and Installation View

Elemen:
E1. ApplicationComponent "Financial Application"
E2. ApplicationComponent "Bank System"
E3. Node "Unix Server Farm"
E4. SystemSoftware "Financial Software" (di dalam E3)
E5. Device "BIBIT Server"
E6. Node "Firewall"
E7. CommunicationNetwork "LAN"
E8. CommunicationNetwork "BIBIT"
E9. Device "NAS File Server"

Hubungan:
R1. Association dari E3 ke E7
R2. Realization dari E4 ke E1
R3. Realization dari E5 ke E2
R4. Association dari E6 ke E8
R5. Association dari E6 ke E7
R6. Association dari E7 ke E9
R7. Association dari E7 ke E5
