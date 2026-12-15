Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 7 elemen dan 4 hubungan.
Judul: Component

Elemen:
E1. ApplicationInterface "Salesforce Services"
E2. ApplicationInterface "Application Interface"
E3. ApplicationComponent "Application1"
E4. ApplicationComponent "Salesforce"
E5. ApplicationComponent "Application2"
E6. Label "Applications interface with Salesforce"
E7. Label "Salesforce interface with other applications"

Hubungan:
R1. Realization dari E4 ke E1
R2. Realization dari E5 ke E2
R3. Serving dari E2 ke E4
R4. Serving dari E1 ke E3
