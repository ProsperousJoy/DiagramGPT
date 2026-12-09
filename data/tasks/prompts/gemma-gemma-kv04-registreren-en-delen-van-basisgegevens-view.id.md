Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 4 elemen dan 3 hubungan.
Judul: KV04 Registreren en delen van basisgegevens view

Elemen:
E1. ApplicationService "Registreren van basisgegevens"
E2. ApplicationService "Delen van basisgegevens"
E3. ApplicationService "Registreren en delen van basisgegevens"
E4. ApplicationComponent "Gegevensmagazijncomponent"

Hubungan:
R1. Aggregation dari E3 ke E2
R2. Aggregation dari E3 ke E1
R3. Realization dari E4 ke E3
