Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 9 hubungan.
Judul: Trust management

Elemen:
E1. BusinessRole "Certificate Authority"
E2. DataObject "Trust List"
E3. DataObject "Competent Authority Certificate"
E4. DataObject "SMP Provider Certificate"
E5. DataObject "Access Point Provider's Certificate"
E6. BusinessRole "Competent Authority"
E7. BusinessRole "SMP Service Provider"
E8. BusinessRole "Access Point Provider"

Hubungan:
R1. Association dari E1 ke E3 "issues"
R2. Association dari E1 ke E4 "issues"
R3. Association dari E1 ke E5 "issues"
R4. Association dari E6 ke E3 "has been issued a"
R5. Association dari E7 ke E4 "has been issued a"
R6. Association dari E8 ke E5
R7. Aggregation dari E2 ke E4
R8. Aggregation dari E2 ke E3
R9. Aggregation dari E2 ke E5
