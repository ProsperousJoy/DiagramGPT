Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 7 elemen dan 5 hubungan.
Judul: KV07 Registreren en delen van zaken view

Elemen:
E1. ApplicationService "Aanmaken, delen, verwijderen en wijzigen van zaken"
E2. ApplicationService "Genereren unieke zaakaanduidingen"
E3. ApplicationService "Automatisch configureren van zaken"
E4. ApplicationService "Registreren en delen van zaken"
E5. ApplicationService "Registreren en delen van zaaktypen"
E6. ApplicationComponent "Zaakregistratiecomponent"
E7. ApplicationComponent "Zaaktypecataloguscomponent"

Hubungan:
R1. Aggregation dari E4 ke E3
R2. Aggregation dari E4 ke E2
R3. Aggregation dari E4 ke E1
R4. Realization dari E7 ke E5
R5. Realization dari E6 ke E4
