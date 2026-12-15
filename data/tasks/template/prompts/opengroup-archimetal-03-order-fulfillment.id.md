Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 10 hubungan.
Judul: 03. Order fulfillment

Elemen:
E1. BusinessRole "Production planner"
E2. BusinessRole "Logistics planner"
E3. BusinessRole "Manufacturing engineer"
E4. BusinessEvent "Contract in place"
E5. BusinessProcess "Activate plan"
E6. BusinessProcess "Activate delivery schedule"
E7. BusinessProcess "Ready production line"
E8. BusinessProcess "Produce order"
E9. BusinessProcess "Send delivery orders"
E10. ApplicationService "ERP"

Hubungan:
R1. Triggering dari E4 ke E5
R2. Triggering dari E5 ke E6
R3. Triggering dari E6 ke E7
R4. Composition dari E6 ke E9
R5. Triggering dari E7 ke E8
R6. Assignment dari E1 ke E5
R7. Assignment dari E2 ke E6
R8. Assignment dari E3 ke E7
R9. Serving dari E10 ke E5
R10. Serving dari E10 ke E6
