Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 7 hubungan.
Judul: KV02 Distribueren en synchroniseren van gegevens view

Elemen:
E1. ApplicationService "Configureren van bronnen en afnemers"
E2. ApplicationService "Configureren van abonnementen"
E3. ApplicationService "Configureren distributieregels"
E4. ApplicationService "Synchroniseren van gegevens"
E5. ApplicationService "Inwinnen van gegevens"
E6. ApplicationService "Distribueren van gegevens"
E7. ApplicationService "Distribueren en synchroniseren van gegevens"
E8. ApplicationComponent "Gegevensdistributiecomponent"

Hubungan:
R1. Aggregation dari E7 ke E4
R2. Aggregation dari E7 ke E5
R3. Aggregation dari E7 ke E6
R4. Aggregation dari E7 ke E3
R5. Aggregation dari E7 ke E1
R6. Aggregation dari E7 ke E2
R7. Realization dari E8 ke E7
