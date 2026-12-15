Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 17 elemen dan 22 hubungan.
Judul: CRM implementation and migration

Elemen:
E1. Plateau "Current state"
E2. Plateau "Transition state"
E3. Plateau "Target state"
E4. BusinessProcess "Process customer order"
E5. BusinessProcess "Approve customer data"
E6. BusinessService "Customer approval service"
E7. ApplicationComponent "CRM system"
E8. BusinessProcess "Track customer order"
E9. BusinessService "Order information service"
E10. ApplicationComponent "Customer order monitoring application"
E11. Deliverable "Redesigned business processes"
E12. Deliverable "Deployed CRM application"
E13. Deliverable "Redesigned business processes"
E14. Deliverable "Deployed Customer order monitoring application"
E15. WorkPackage "CRM project"
E16. WorkPackage "Customer order monitoring project"
E17. WorkPackage "CRM transformation program"

Hubungan:
R1. Realization dari E16 ke E13
R2. Realization dari E16 ke E14
R3. Realization dari E15 ke E11
R4. Realization dari E15 ke E12
R5. Triggering dari E1 ke E2
R6. Aggregation dari E2 ke E7
R7. Aggregation dari E2 ke E5
R8. Aggregation dari E2 ke E4
R9. Triggering dari E2 ke E3
R10. Aggregation dari E2 ke E6
R11. Aggregation dari E3 ke E10
R12. Aggregation dari E3 ke E8
R13. Aggregation dari E3 ke E9
R14. Realization dari E12 ke E7
R15. Aggregation dari E17 ke E16
R16. Aggregation dari E17 ke E15
R17. Realization dari E11 ke E6
R18. Realization dari E11 ke E4
R19. Realization dari E11 ke E5
R20. Realization dari E13 ke E8
R21. Realization dari E13 ke E9
R22. Realization dari E14 ke E10
