Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 6 elemen dan 5 hubungan.
Judul: KV03 Inwinnen en routeren van notificaties view

Elemen:
E1. ApplicationService "Routeren van notificaties"
E2. ApplicationService "Configureren van bronnen en afnemers"
E3. ApplicationService "Configureren van abonnementen"
E4. ApplicationService "Ontvangen van notificaties"
E5. ApplicationService "Inwinnen en routeren van notificaties"
E6. ApplicationComponent "Notificatierouteringcomponent"

Hubungan:
R1. Aggregation dari E5 ke E2
R2. Aggregation dari E5 ke E3
R3. Aggregation dari E5 ke E4
R4. Aggregation dari E5 ke E1
R5. Realization dari E6 ke E5
