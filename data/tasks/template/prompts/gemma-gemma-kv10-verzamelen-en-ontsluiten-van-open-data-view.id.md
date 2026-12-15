Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 5 elemen dan 4 hubungan.
Judul: KV10 Verzamelen en ontsluiten van open data view

Elemen:
E1. ApplicationService "Inwinnen van open data"
E2. ApplicationService "Delen van open data"
E3. ApplicationService "Transformeren van open data"
E4. ApplicationService "Verzamelen en ontsluiten van open data"
E5. ApplicationComponent "Open-data-portaalcomponent"

Hubungan:
R1. Aggregation dari E4 ke E2
R2. Aggregation dari E4 ke E1
R3. Aggregation dari E4 ke E3
R4. Realization dari E5 ke E4
