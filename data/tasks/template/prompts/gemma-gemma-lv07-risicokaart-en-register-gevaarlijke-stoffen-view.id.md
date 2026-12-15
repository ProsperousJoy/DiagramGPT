Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 5 elemen dan 4 hubungan.
Judul: LV07 Risicokaart en -register gevaarlijke stoffen view

Elemen:
E1. BusinessService "Inzicht in risicobronnen"
E2. BusinessService "Risico-informatie over eigen woonomgeving"
E3. ApplicationComponent "Risicoregister gevaarlijke stoffen"
E4. ApplicationComponent "Risicokaart.nl"
E5. ApplicationService "Bijhouding risico's gevaarlijke stoffen"

Hubungan:
R1. Realization dari E3 ke E5
R2. Realization dari E3 ke E1
R3. Flow dari E3 ke E4
R4. Realization dari E4 ke E2
