Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 16 hubungan.
Judul: Cargo Technology Diagram

Elemen:
E1. ApplicationService "Cargo Control System"
E2. ApplicationService "Cargo Forwarding System"
E3. ApplicationService "Cargo Management System"
E4. ApplicationService "Warehouse Management System"
E5. ApplicationFunction "Departure Control System"
E6. ApplicationFunction "Cargo Forwarding System"
E7. ApplicationFunction "Freight Planning System"
E8. ApplicationFunction "Warehouse Management System"
E9. ApplicationFunction "Cargo Tracking Application"
E10. ApplicationComponent "CUPPS Platform"
E11. ApplicationComponent "Common Enterprise Software Platform or Cloud Enterprise Platform"
E12. ApplicationComponent "Tracking Platform"
E13. ApplicationComponent "Communication and Messaging Platform"
E14. ApplicationFunction "TTY"
E15. ApplicationFunction "ACARS"
E16. ApplicationFunction "E-MAIL"

Hubungan:
R1. Assignment dari E12 ke E9
R2. Assignment dari E10 ke E5
R3. Assignment dari E13 ke E14
R4. Assignment dari E13 ke E16
R5. Assignment dari E13 ke E15
R6. Serving dari E11 ke E13
R7. Serving dari E11 ke E12
R8. Serving dari E11 ke E10
R9. Assignment dari E11 ke E6
R10. Assignment dari E11 ke E7
R11. Assignment dari E11 ke E8
R12. Realization dari E9 ke E1
R13. Realization dari E5 ke E1
R14. Realization dari E6 ke E2
R15. Realization dari E7 ke E3
R16. Realization dari E8 ke E4
