Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 7 elemen dan 6 hubungan.
Judul: 007 An Application Using Another Applicaiton

Elemen:
E1. BusinessProcess "Business Process"
E2. ApplicationService "A (Application Service)"
E3. ApplicationComponent "A (Application Component)"
E4. ApplicationFunction "A (Application Function)"
E5. ApplicationService "B (Application Service)"
E6. ApplicationFunction "B (Application Function)"
E7. ApplicationComponent "B (Application Component)"

Hubungan:
R1. Assignment dari E3 ke E4
R2. Assignment dari E7 ke E6
R3. Realization dari E4 ke E2
R4. Realization dari E6 ke E5
R5. Serving dari E5 ke E4
R6. Serving dari E2 ke E1
