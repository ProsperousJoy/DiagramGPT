Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 5 elemen dan 4 hubungan.
Judul: KV06 Registreren en delen van loggegevens view

Elemen:
E1. ApplicationService "Delen loggegevens"
E2. ApplicationService "Configureren van loggingbronnen"
E3. ApplicationService "Registreren loggegevens"
E4. ApplicationService "Registreren en delen van AVG logging"
E5. ApplicationComponent "Verwerkingenloggingcomponent"

Hubungan:
R1. Aggregation dari E4 ke E2
R2. Aggregation dari E4 ke E3
R3. Aggregation dari E4 ke E1
R4. Realization dari E5 ke E4
