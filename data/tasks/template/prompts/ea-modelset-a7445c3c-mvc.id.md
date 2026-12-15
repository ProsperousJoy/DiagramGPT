Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 3 elemen dan 3 hubungan.
Judul: MVC

Elemen:
E1. ApplicationInterface "Näkymä (View)"
E2. ApplicationFunction "Käsittelijä (Controller)"
E3. DataObject "Malli (Model)"

Hubungan:
R1. Serving dari E1 ke E2
R2. Access dengan accessType=Write dari E1 ke E3
R3. Access dengan accessType=Write dari E2 ke E3
