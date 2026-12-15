Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 16 hubungan.
Judul: Register order_new_IT

Elemen:
E1. BusinessActor "DC Benelux"
E2. BusinessService "Order registration service"
E3. BusinessProcess "Register order"
E4. BusinessProcess "Create order" (di dalam E3)
E5. BusinessProcess "Verify total exposure to customer" (di dalam E3)
E6. BusinessProcess "Accept order" (di dalam E3)
E7. BusinessEvent "Customer order"
E8. ApplicationService "Verify customer exposure service"
E9. ApplicationService "Order administration service"
E10. BusinessEvent "Customer order update"
E11. BusinessProcess "Track customer order"
E12. ApplicationComponent "CRM system"
E13. ApplicationService "Total customer debt information service"
E14. ApplicationComponent "Financial application"
E15. ApplicationCollaboration "Total customer debt"
E16. ApplicationComponent "EAI bus"

Hubungan:
R1. Realization dari E3 ke E2
R2. Triggering dari E5 ke E6
R3. Triggering dari E4 ke E5
R4. Triggering dari E6 ke E10
R5. Triggering dari E7 ke E3
R6. Triggering dari E10 ke E11
R7. Serving dari E13 ke E12
R8. Serving dari E8 ke E5
R9. Serving dari E9 ke E4
R10. Serving dari E9 ke E6
R11. Realization dari E12 ke E8
R12. Realization dari E12 ke E9
R13. Assignment dari E1 ke E3
R14. Aggregation dari E15 ke E14
R15. Aggregation dari E15 ke E16
R16. Realization dari E15 ke E13
