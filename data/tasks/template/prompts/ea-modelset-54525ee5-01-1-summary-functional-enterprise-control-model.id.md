Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 13 hubungan.
Judul: 01-1. Summary functional enterprise-control model

Elemen:
E1. BusinessFunction "Enterprise: Business Planning & Logistics business functions"
E2. BusinessFunction "Control: Manufacturing Operations & Control business functions"
E3. BusinessInterface "Enterprise-control functional interface"
E4. BusinessService "Enterprise functional integration"
E5. BusinessService "Control functional integration"
E6. ApplicationInterface "Enterprise-control application interface"
E7. ApplicationFunction "Enterprise application functions"
E8. ApplicationService "Enterprise application integration"
E9. ApplicationService "Control application Integration"
E10. ApplicationFunction "Control application functions"

Hubungan:
R1. Serving dari E8 ke E7
R2. Serving dari E8 ke E4
R3. Serving dari E9 ke E5
R4. Serving dari E9 ke E10
R5. Serving dari E6 ke E3
R6. Serving dari E6 ke E8
R7. Serving dari E6 ke E9
R8. Serving dari E7 ke E1
R9. Serving dari E10 ke E2
R10. Serving dari E4 ke E3
R11. Serving dari E4 ke E1
R12. Serving dari E5 ke E3
R13. Serving dari E5 ke E2
