Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 6 elemen dan 5 hubungan.
Judul: KV01 Aanleveren van informatie view

Elemen:
E1. ApplicationService "Authenticeren ketenpartner"
E2. ApplicationService "Aanleveren van zaakinformatie"
E3. ApplicationService "Aanleveren van verantwoordingsinformatie"
E4. ApplicationService "Aanleveren van statistische informatie"
E5. ApplicationService "Aanleveren van informatie"
E6. ApplicationComponent "Ketenpartner-portaalcomponent"

Hubungan:
R1. Aggregation dari E5 ke E4
R2. Aggregation dari E5 ke E3
R3. Aggregation dari E5 ke E1
R4. Aggregation dari E5 ke E2
R5. Realization dari E6 ke E5
