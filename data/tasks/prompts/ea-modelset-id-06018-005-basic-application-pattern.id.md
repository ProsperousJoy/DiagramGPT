Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 5 elemen dan 5 hubungan.
Judul: 005 Basic Application Pattern

Elemen:
E1. ApplicationService "(Application Service)"
E2. ApplicationInterface "(Application Interface)"
E3. DataObject "(Data Object)"
E4. ApplicationFunction "(Application Function)"
E5. ApplicationComponent "(Application Component)"

Hubungan:
R1. Assignment dari E5 ke E4 "perform"
R2. Composition dari E5 ke E2 "Compose"
R3. Access dengan accessType=Write dari E4 ke E3 "Access"
R4. Realization dari E4 ke E1 "Realize"
R5. Assignment dari E2 ke E1 "perform"
