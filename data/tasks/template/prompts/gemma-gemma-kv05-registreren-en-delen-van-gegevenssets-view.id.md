Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 5 elemen dan 4 hubungan.
Judul: KV05 Registreren en delen van gegevenssets view

Elemen:
E1. ApplicationService "Inzamelen en transformeren van gegevens"
E2. ApplicationService "Opslaan van gegevenssets"
E3. ApplicationService "Delen van gegevenssets"
E4. ApplicationService "Registreren en delen van gegevenssets"
E5. ApplicationComponent "Data-warehousecomponent"

Hubungan:
R1. Aggregation dari E4 ke E1
R2. Aggregation dari E4 ke E2
R3. Aggregation dari E4 ke E3
R4. Realization dari E5 ke E4
