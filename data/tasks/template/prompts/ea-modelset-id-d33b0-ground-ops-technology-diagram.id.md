Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 19 elemen dan 20 hubungan.
Judul: Ground Ops Technology Diagram

Elemen:
E1. ApplicationService "Load Planning Tool"
E2. ApplicationService "Resource Planning Tool"
E3. ApplicationService "Airport Management System"
E4. ApplicationService "Passenger and Departure Control System"
E5. ApplicationFunction "Resource Planning Tool"
E6. ApplicationFunction "Airport Management System"
E7. ApplicationFunction "Airline Management System"
E8. ApplicationFunction "Passenger and Baggage Processing Application/Departure Control System"
E9. ApplicationFunction "Load Planning Tool"
E10. ApplicationComponent "Common Enterprise Software Platform or Cloud Enterprise Platform"
E11. ApplicationComponent "Tracking Platform"
E12. ApplicationComponent "CUPPS Platform"
E13. ApplicationComponent "Communication and Messaging Platform"
E14. ApplicationFunction "Baggage Tracking Application"
E15. ApplicationFunction "TTY"
E16. ApplicationFunction "ACARS"
E17. ApplicationFunction "E-MAIL"
E18. ApplicationFunction "(other) ..."
E19. ApplicationService "Baggage Tracking System"

Hubungan:
R1. Assignment dari E10 ke E7
R2. Assignment dari E10 ke E6
R3. Assignment dari E10 ke E9
R4. Assignment dari E10 ke E5
R5. Serving dari E10 ke E13
R6. Serving dari E10 ke E11
R7. Serving dari E10 ke E12
R8. Realization dari E5 ke E2
R9. Realization dari E9 ke E1
R10. Realization dari E6 ke E3
R11. Realization dari E7 ke E4
R12. Serving dari E19 ke E8
R13. Assignment dari E13 ke E15
R14. Assignment dari E13 ke E16
R15. Assignment dari E13 ke E17
R16. Assignment dari E13 ke E18
R17. Assignment dari E11 ke E14
R18. Realization dari E14 ke E19
R19. Assignment dari E12 ke E8
R20. Realization dari E8 ke E4
