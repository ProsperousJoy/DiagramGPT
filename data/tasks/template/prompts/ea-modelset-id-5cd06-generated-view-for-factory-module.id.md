Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 5 elemen dan 4 hubungan.
Judul: Generated View for Factory Module

Elemen:
E1. ApplicationComponent "Portal Application"
E2. DataObject "Primitive Data Object"
E3. ApplicationComponent "Factory Module"
E4. ApplicationComponent "Egress Component"
E5. ApplicationComponent "Parser Application"

Hubungan:
R1. Serving dari E4 ke E3
R2. Aggregation dari E5 ke E4
R3. Access dengan accessType=Write dari E1 ke E2
R4. Triggering dari E1 ke E5
