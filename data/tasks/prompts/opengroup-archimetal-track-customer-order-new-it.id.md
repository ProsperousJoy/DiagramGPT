Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 10 hubungan.
Judul: Track customer order_new_IT

Elemen:
E1. BusinessService "Order information service"
E2. BusinessProcess "Track customer order"
E3. BusinessProcess "Send notification to customer" (di dalam E2)
E4. BusinessProcess "Prepare notification message" (di dalam E2)
E5. BusinessActor "HQ"
E6. BusinessEvent "Customer order update"
E7. ApplicationService "Customer order tracking service"
E8. ApplicationComponent "Customer order monitoring application"
E9. ApplicationService "Customer information service"
E10. ApplicationComponent "CRM system"
E11. ApplicationCollaboration "Customer order status"
E12. ApplicationComponent "EAI bus"

Hubungan:
R1. Realization dari E2 ke E1
R2. Triggering dari E4 ke E3
R3. Serving dari E7 ke E2
R4. Triggering dari E6 ke E2
R5. Realization dari E8 ke E7
R6. Serving dari E9 ke E8
R7. Assignment dari E5 ke E2
R8. Aggregation dari E11 ke E10
R9. Aggregation dari E11 ke E12
R10. Realization dari E11 ke E9
