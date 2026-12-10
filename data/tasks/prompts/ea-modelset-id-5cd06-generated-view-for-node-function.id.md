Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 12 hubungan.
Judul: Generated View for Node Function

Elemen:
E1. Product "Blockchain Service"
E2. ApplicationComponent "Contract Module" (di dalam E1)
E3. ApplicationInterface "Application Binary Interface"
E4. BusinessFunction "Blockchain Function" (di dalam E1)
E5. BusinessProcess "Transaction Validation" (di dalam E1)
E6. BusinessProcess "Network Process Event Stream"
E7. BusinessService "Data Interchange Service"
E8. BusinessFunction "Node Function" (di dalam E1)
E9. BusinessObject "Business Object"
E10. BusinessEvent "Succesful Transaction Event"
E11. DataObject "Contract Data Object" (di dalam E1)
E12. BusinessService "Blockchain Business Service"
E13. BusinessObject "Application Persistance Layer"

Hubungan:
R1. Access dengan accessType=Write dari E10 ke E9
R2. Triggering dari E10 ke E12
R3. Realization dari E1 ke E3
R4. Aggregation dari E1 ke E9
R5. Composition dari E8 ke E5
R6. Composition dari E4 ke E5
R7. Association dari E11 ke E13
R8. Composition dari E6 ke E5
R9. Realization dari E6 ke E7
R10. Composition dari E12 ke E7
R11. Association dari E13 ke E9
R12. Serving dari E3 ke E6
