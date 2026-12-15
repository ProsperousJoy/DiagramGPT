Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 9 hubungan.
Judul: Generated View for Network Process

Elemen:
E1. BusinessActor "Trading Channel"
E2. BusinessService "Data Interchange Service"
E3. BusinessRole "Business User"
E4. BusinessProcess "Network Process Event Stream"
E5. BusinessEvent "Event Application"
E6. BusinessProcess "Message Queue" (di dalam E4)
E7. BusinessProcess "Routing Process" (di dalam E4)
E8. BusinessProcess "Transaction Validation" (di dalam E4)
E9. BusinessProcess "Message Broker Process" (di dalam E4)
E10. BusinessEvent "Succesful Transaction Event"
E11. BusinessObject "Application Persistance Layer"

Hubungan:
R1. Realization dari E4 ke E2
R2. Triggering dari E6 ke E7
R3. Access dengan accessType=Write dari E6 ke E11
R4. Composition dari E7 ke E8
R5. Access dengan accessType=Write dari E9 ke E11
R6. Triggering dari E9 ke E10
R7. Triggering dari E5 ke E6
R8. Assignment dari E3 ke E4
R9. Serving dari E2 ke E1
