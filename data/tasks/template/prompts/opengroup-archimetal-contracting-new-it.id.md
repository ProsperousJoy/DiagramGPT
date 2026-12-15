Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 17 hubungan.
Judul: Contracting_new_IT

Elemen:
E1. BusinessActor "DC Benelux"
E2. BusinessProcess "Develop contract"
E3. BusinessProcess "Register customer" (di dalam E2)
E4. BusinessProcess "Approve customer data" (di dalam E2)
E5. BusinessProcess "Evaluate credit risk" (di dalam E2)
E6. BusinessProcess "Define pricing policy" (di dalam E2)
E7. BusinessProcess "Accept proposal" (di dalam E2)
E8. BusinessProcess "Send to customer" (di dalam E2)
E9. BusinessEvent "Inquiry"
E10. ApplicationService "Customer administration service"
E11. ApplicationService "Customer credit analysis service"
E12. ApplicationService "Contract creating service"
E13. ApplicationService "Contract printing service"
E14. ApplicationComponent "CRM system"

Hubungan:
R1. Triggering dari E5 ke E6
R2. Triggering dari E7 ke E8
R3. Triggering dari E6 ke E7
R4. Triggering dari E3 ke E4
R5. Triggering dari E4 ke E5
R6. Triggering dari E9 ke E2
R7. Realization dari E14 ke E10
R8. Realization dari E14 ke E11
R9. Realization dari E14 ke E12
R10. Realization dari E14 ke E13
R11. Serving dari E10 ke E3
R12. Serving dari E10 ke E4
R13. Serving dari E10 ke E6
R14. Serving dari E11 ke E5
R15. Serving dari E12 ke E7
R16. Serving dari E13 ke E8
R17. Assignment dari E1 ke E2
