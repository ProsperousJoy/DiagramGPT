Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 8 hubungan.
Judul: 030 Assembly Line with Interface and Operator

Elemen:
E1. Facility "Factory"
E2. BusinessRole "Operator"
E3. Equipment "Assembly Line"
E4. TechnologyInterface "Control Panel"
E5. Material "Computer Module"
E6. TechnologyProcess "Assemble Dalek"
E7. Material "Dalek"
E8. Material "Body"

Hubungan:
R1. Assignment dari E1 ke E2
R2. Assignment dari E1 ke E3
R3. Composition dari E3 ke E4
R4. Assignment dari E3 ke E6
R5. Serving dari E4 ke E2
R6. Access dengan accessType=ReadWrite dari E6 ke E5
R7. Access dengan accessType=ReadWrite dari E6 ke E8
R8. Access dengan accessType=Write dari E6 ke E7
