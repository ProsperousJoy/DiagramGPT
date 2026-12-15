Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 10 hubungan.
Judul: TB04 Target IT Architecture

Elemen:
E1. BusinessFunction "Service Desk"
E2. BusinessFunction "Customer Support"
E3. BusinessFunction "Application Support"
E4. BusinessFunction "Mobile Engineering"
E5. BusinessFunction "Remote Infrastructure Support"
E6. ApplicationComponent "Service Desk Application"
E7. ApplicationInterface "Interface"
E8. BusinessProcess "Incident Management"
E9. BusinessProcess "Problem Management"
E10. BusinessProcess "Service Change Management"
E11. ApplicationComponent "Monitoring System"

Hubungan:
R1. Serving dari E6 ke E1
R2. Serving dari E6 ke E2
R3. Serving dari E6 ke E3
R4. Serving dari E6 ke E4
R5. Serving dari E6 ke E5
R6. Association dari E6 ke E7
R7. Realization dari E6 ke E10
R8. Realization dari E6 ke E9
R9. Realization dari E6 ke E8
R10. Association dari E7 ke E11
