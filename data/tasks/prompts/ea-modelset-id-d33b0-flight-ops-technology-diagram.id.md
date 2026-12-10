Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 25 elemen dan 27 hubungan.
Judul: Flight Ops Technology Diagram

Elemen:
E1. ApplicationService "Flight Deck Support System"
E2. ApplicationService "Cabin Crew Support System"
E3. ApplicationService "Onboard Communication System"
E4. ApplicationService "Operations Control System"
E5. ApplicationService "Slot Manager"
E6. ApplicationFunction "Electronic Flight Bag"
E7. ApplicationFunction "ACARS"
E8. ApplicationFunction "Purser Mobile Device"
E9. ApplicationFunction "Onboard Interphone"
E10. ApplicationFunction "Operations Control System"
E11. ApplicationFunction "Slot Monitor"
E12. ApplicationComponent "Flight Support"
E13. ApplicationComponent "Operation Control"
E14. ApplicationFunction "Data Exchange System (DAS)"
E15. ApplicationService "Crew Management System"
E16. ApplicationService "Flight Planning Tool"
E17. ApplicationFunction "Pairing Maintenance System"
E18. ApplicationFunction "Crew Assignment & Roster Optimization System"
E19. ApplicationFunction "Fleet Assignment & Optimization System"
E20. ApplicationFunction "Data Exchange System (DAS)"
E21. ApplicationFunction "Pairing Construction & Optimization System"
E22. ApplicationFunction "Flight Plan Calculation System"
E23. ApplicationComponent "Operational Flight Planning"
E24. ApplicationFunction "Crew Assignment System (CAS)"
E25. ApplicationComponent "Crew Management"

Hubungan:
R1. Assignment dari E23 ke E19
R2. Assignment dari E23 ke E22
R3. Assignment dari E23 ke E20
R4. Assignment dari E13 ke E14
R5. Assignment dari E13 ke E24
R6. Assignment dari E13 ke E17
R7. Assignment dari E13 ke E11
R8. Assignment dari E13 ke E10
R9. Assignment dari E25 ke E21
R10. Assignment dari E25 ke E18
R11. Assignment dari E12 ke E7
R12. Assignment dari E12 ke E9
R13. Assignment dari E12 ke E8
R14. Assignment dari E12 ke E6
R15. Realization dari E19 ke E16
R16. Realization dari E22 ke E16
R17. Realization dari E21 ke E15
R18. Realization dari E18 ke E15
R19. Realization dari E10 ke E4
R20. Realization dari E11 ke E5
R21. Serving dari E17 ke E21
R22. Serving dari E24 ke E18
R23. Association dari E14 ke E20
R24. Realization dari E6 ke E1
R25. Realization dari E8 ke E2
R26. Realization dari E9 ke E3
R27. Realization dari E7 ke E1
