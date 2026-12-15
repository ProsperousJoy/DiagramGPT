Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 14 hubungan.
Judul: Generated View for Contract Artifact

Elemen:
E1. BusinessProcess "Transaction Validation"
E2. ApplicationComponent "Factory Module"
E3. BusinessProcess "Routing Process"
E4. BusinessService "Blockchain Business Service"
E5. BusinessEvent "Succesful Transaction Event"
E6. BusinessService "Data Interchange Service"
E7. DataObject "Contract Data Object"
E8. ApplicationService "Tokenization Service"
E9. ApplicationService "Data Application Service"
E10. DataObject "Primitive Data Object"
E11. Artifact "Contract Artifact"
E12. Contract "Contract" (di dalam E11)
E13. Artifact "Primitive Artifact"
E14. Contract "Primitive" (di dalam E13)

Hubungan:
R1. Realization dari E13 ke E10
R2. Access dengan accessType=Write dari E9 ke E10
R3. Realization dari E9 ke E6
R4. Access dengan accessType=Write dari E9 ke E7
R5. Composition dari E4 ke E6
R6. Access dengan accessType=Write dari E4 ke E7
R7. Triggering dari E4 ke E3
R8. Triggering dari E4 ke E1
R9. Access dengan accessType=Write dari E2 ke E7
R10. Realization dari E2 ke E5
R11. Composition dari E3 ke E1
R12. Triggering dari E1 ke E2
R13. Triggering dari E5 ke E8
R14. Access dengan accessType=Write dari E8 ke E11
