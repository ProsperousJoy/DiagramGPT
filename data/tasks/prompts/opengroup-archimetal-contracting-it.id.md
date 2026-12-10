Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 14 hubungan.
Judul: Contracting_IT

Elemen:
E1. BusinessProcess "Develop contract"
E2. BusinessProcess "Register customer" (di dalam E1)
E3. BusinessProcess "Evaluate credit risk" (di dalam E1)
E4. BusinessProcess "Define pricing policy" (di dalam E1)
E5. BusinessProcess "Accept proposal" (di dalam E1)
E6. BusinessProcess "Send to customer" (di dalam E1)
E7. BusinessEvent "Inquiry"
E8. ApplicationService "Contract printing service"
E9. ApplicationService "Customer administration service"
E10. ApplicationService "Customer credit analysis service"
E11. ApplicationService "Contract creating service"
E12. ApplicationComponent "Customer data management application"

Hubungan:
R1. Triggering dari E3 ke E4
R2. Triggering dari E5 ke E6
R3. Triggering dari E4 ke E5
R4. Triggering dari E2 ke E3
R5. Triggering dari E7 ke E1
R6. Serving dari E8 ke E6
R7. Serving dari E9 ke E2
R8. Serving dari E9 ke E4
R9. Serving dari E11 ke E5
R10. Realization dari E12 ke E8
R11. Realization dari E12 ke E9
R12. Realization dari E12 ke E10
R13. Realization dari E12 ke E11
R14. Serving dari E10 ke E3
