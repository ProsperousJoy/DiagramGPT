Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 12 hubungan.
Judul: Service Realisation View

Elemen:
E1. BusinessRole "Customer"
E2. BusinessService "Insurance Application Service"
E3. BusinessService "Claim Registration Service"
E4. BusinessService "Claims Payment Service"
E5. BusinessService "Customer Information Service"
E6. BusinessService "Premium Payment Service"
E7. BusinessProcess "Close Contract"
E8. BusinessProcess "Handle Claim"
E9. BusinessProcess "Inform Customer"
E10. BusinessProcess "Collect Premium"

Hubungan:
R1. Triggering dari E8 ke E9
R2. Realization dari E8 ke E4
R3. Realization dari E8 ke E3
R4. Triggering dari E9 ke E10
R5. Realization dari E9 ke E5
R6. Realization dari E7 ke E2
R7. Realization dari E10 ke E6
R8. Serving dari E3 ke E1
R9. Serving dari E2 ke E1
R10. Serving dari E5 ke E1
R11. Serving dari E4 ke E1
R12. Serving dari E6 ke E1
