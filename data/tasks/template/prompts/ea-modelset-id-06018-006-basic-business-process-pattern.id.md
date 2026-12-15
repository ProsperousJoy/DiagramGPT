Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 6 elemen dan 6 hubungan.
Judul: 006 Basic Business Process Pattern

Elemen:
E1. BusinessService "Business Service"
E2. BusinessInterface "Business Interface"
E3. BusinessObject "Business Object"
E4. BusinessProcess "Business Process"
E5. BusinessRole "Business Role"
E6. BusinessActor "Business Actor"

Hubungan:
R1. Assignment dari E2 ke E1
R2. Realization dari E4 ke E1
R3. Access dengan accessType=Write dari E4 ke E3
R4. Assignment dari E5 ke E4 "perform"
R5. Composition dari E5 ke E2
R6. Assignment dari E6 ke E5
