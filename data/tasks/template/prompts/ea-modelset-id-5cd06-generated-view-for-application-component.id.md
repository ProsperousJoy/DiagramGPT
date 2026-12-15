Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 5 elemen dan 4 hubungan.
Judul: Generated View for Application Component

Elemen:
E1. BusinessActor "Trading Channel"
E2. BusinessService "Data Interchange Service"
E3. BusinessProcess "Network Process Event Stream"
E4. ApplicationService "Data Application Service"
E5. ApplicationComponent "Enterprise Message System"

Hubungan:
R1. Realization dari E5 ke E4
R2. Serving dari E4 ke E3
R3. Serving dari E2 ke E1
R4. Realization dari E3 ke E2
