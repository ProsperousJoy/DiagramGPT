Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 14 hubungan.
Judul: 005+006 Basic Applision used by Basic Business Process

Elemen:
E1. BusinessService "Business Service"
E2. BusinessInterface "Business Interface"
E3. BusinessObject "Business Object"
E4. BusinessProcess "Business Process"
E5. BusinessRole "Business Role"
E6. BusinessActor "Business Actor"
E7. ApplicationService "(Application Service)"
E8. ApplicationInterface "(Application Interface)"
E9. DataObject "(Data Object)"
E10. ApplicationFunction "(Application Function)"
E11. ApplicationComponent "(Application Component)"

Hubungan:
R1. Assignment dari E2 ke E1
R2. Realization dari E4 ke E1
R3. Access dengan accessType=Write dari E4 ke E3
R4. Assignment dari E5 ke E4 "perform"
R5. Composition dari E5 ke E2
R6. Assignment dari E6 ke E5
R7. Composition dari E11 ke E8 "Compose"
R8. Assignment dari E11 ke E10 "perform"
R9. Access dengan accessType=Write dari E10 ke E9 "Access"
R10. Realization dari E10 ke E7 "Realize"
R11. Assignment dari E8 ke E7 "perform"
R12. Serving dari E8 ke E5
R13. Serving dari E7 ke E4
R14. Realization dari E9 ke E3 "Realize"
