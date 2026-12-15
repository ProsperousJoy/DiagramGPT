Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 8 hubungan.
Judul: KV08 Routeren en transformeren van berichten view

Elemen:
E1. ApplicationService "Transformeren van berichten"
E2. ApplicationService "Routeren van berichten"
E3. ApplicationService "Orkestreren van berichten"
E4. ApplicationService "Ontvangen van berichten"
E5. ApplicationService "Monitoren van berichtenverkeer"
E6. ApplicationService "Loggen van berichtenverkeer"
E7. ApplicationService "Beveiligen van berichtenverkeer"
E8. ApplicationService "Routeren en transformeren van berichten"
E9. ApplicationComponent "Gemeentelijke servicebuscomponent"

Hubungan:
R1. Aggregation dari E8 ke E6
R2. Aggregation dari E8 ke E2
R3. Aggregation dari E8 ke E7
R4. Aggregation dari E8 ke E1
R5. Aggregation dari E8 ke E3
R6. Aggregation dari E8 ke E4
R7. Aggregation dari E8 ke E5
R8. Realization dari E9 ke E8
