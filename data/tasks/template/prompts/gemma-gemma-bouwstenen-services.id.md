Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 5 elemen dan 6 hubungan.
Judul: Bouwstenen-services

Elemen:
E1. BusinessService "Bedrijfsservice"
E2. BusinessProcess "Bedrijfsproces"
E3. BusinessService "Deelservice"
E4. BusinessProcess "Deelproces"
E5. BusinessProcess "Processtap"

Hubungan:
R1. Aggregation dari E1 ke E3
R2. Aggregation dari E2 ke E4
R3. Realization dari E2 ke E1
R4. Aggregation dari E4 ke E5
R5. Realization dari E4 ke E3
R6. Realization dari E5 ke E3
