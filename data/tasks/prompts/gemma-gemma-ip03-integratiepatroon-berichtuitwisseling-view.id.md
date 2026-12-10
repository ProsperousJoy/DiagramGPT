Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 7 elemen dan 7 hubungan.
Judul: IP03 Integratiepatroon berichtuitwisseling view

Elemen:
E1. ApplicationComponent "Informatiesysteem A"
E2. ApplicationComponent "Informatiesysteem B"
E3. ApplicationComponent "Informatiesysteem C"
E4. ApplicationService "Aanleveren bericht door bron"
E5. ApplicationService "Verzenden bericht naar afnemers"
E6. DataObject "Bericht"
E7. ApplicationComponent "Gemeentelijke servicebuscomponent"

Hubungan:
R1. Realization dari E7 ke E4
R2. Realization dari E7 ke E5
R3. Serving dari E4 ke E1
R4. Serving dari E5 ke E3
R5. Serving dari E5 ke E2
R6. Association dari E5 ke E6
R7. Association dari E6 ke E4
