Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 7 elemen dan 5 hubungan.
Judul: Web2 MVC

Elemen:
E1. Device "Päätelaite"
E2. Container "MVC Malli" (di dalam E1)
E3. BusinessActor "Loppukäyttäjä"
E4. ApplicationInterface "HTML-sivu / Näkymä (View)" (di dalam E2)
E5. ApplicationComponent "Käsittelijä (Controller)" (di dalam E2)
E6. BusinessObject "Käsitemalli"
E7. DataObject "JSON Malli (Model)" (di dalam E2)

Hubungan:
R1. Triggering dari E3 ke E4
R2. Access dengan accessType=Write dari E5 ke E7
R3. Realization dari E7 ke E6
R4. Access dengan accessType=Write dari E4 ke E7
R5. Association dari E4 ke E5
