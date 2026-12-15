Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 7 elemen dan 12 hubungan.
Judul: IP01 Gedeelde database integratiestijl view

Elemen:
E1. ApplicationComponent "Informatiesysteem A"
E2. ApplicationComponent "Informatiesysteem B"
E3. ApplicationService "Creëer gegeven"
E4. ApplicationService "Verwijder gegeven"
E5. ApplicationService "Muteer gegeven"
E6. ApplicationService "Lees gegeven"
E7. ApplicationComponent "Database Management Systeem (DBMS)"

Hubungan:
R1. Serving dari E3 ke E2
R2. Serving dari E3 ke E1
R3. Serving dari E4 ke E2
R4. Serving dari E4 ke E1
R5. Serving dari E5 ke E2
R6. Serving dari E5 ke E1
R7. Serving dari E6 ke E2
R8. Serving dari E6 ke E1
R9. Realization dari E7 ke E4
R10. Realization dari E7 ke E5
R11. Realization dari E7 ke E6
R12. Realization dari E7 ke E3
