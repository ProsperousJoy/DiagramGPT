Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 5 elemen dan 4 hubungan.
Judul: GP05 Verbinden binnengemeentelijke componenten

Elemen:
E1. ApplicationComponent "Informatiesysteem A"
E2. ApplicationService "Applicatieservice"
E3. ApplicationService "Servicebuscomponentservice"
E4. ApplicationComponent "Informatiesysteem B"
E5. ApplicationComponent "Gemeentelijke servicebuscomponent"

Hubungan:
R1. Realization dari E5 ke E3 "realiseert"
R2. Realization dari E1 ke E2 "realiseert"
R3. Serving dari E3 ke E4 "wordt gebruikt door"
R4. Aggregation dari E3 ke E2 "is onderdeel van"
