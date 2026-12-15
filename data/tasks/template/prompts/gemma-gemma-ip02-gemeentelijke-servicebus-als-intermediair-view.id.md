Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 5 elemen dan 4 hubungan.
Judul: IP02 Gemeentelijke servicebus als intermediair view

Elemen:
E1. ApplicationService "Applicatieservice"
E2. ApplicationService "Servicebuscomponentservice"
E3. ApplicationComponent "Informatiesysteem B"
E4. ApplicationComponent "Informatiesysteem A"
E5. ApplicationComponent "Gemeentelijke servicebuscomponent"

Hubungan:
R1. Realization dari E4 ke E1 "realiseert"
R2. Serving dari E2 ke E3 "wordt gebruikt door"
R3. Aggregation dari E2 ke E1 "is onderdeel van"
R4. Realization dari E5 ke E2 "realiseert"
