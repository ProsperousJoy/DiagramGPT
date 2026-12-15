Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 25 elemen dan 23 hubungan.
Judul: 02. Order-to-contract

Elemen:
E1. BusinessRole "Sales representative"
E2. BusinessRole "Credit specialist"
E3. BusinessRole "Manufacturing engineer"
E4. BusinessCollaboration (tanpa label)
E5. BusinessRole "Account manager" (di dalam E4)
E6. BusinessRole "Sales manager" (di dalam E4)
E7. BusinessRole "Proposal specialist" (di dalam E4)
E8. BusinessRole "Production manager" (di dalam E4)
E9. BusinessProcess "Evaluate customer credit"
E10. BusinessRole "Customer representative"
E11. BusinessEvent "New order received"
E12. BusinessProcess "Enter order"
E13. BusinessProcess "Develop approved proposal"
E14. BusinessProcess "Accept proposal"
E15. BusinessEvent "Contract in place"
E16. BusinessProcess "Plan order"
E17. AndJunction (tanpa label)
E18. AndJunction (tanpa label)
E19. BusinessProcess "Design" (di dalam E16)
E20. BusinessProcess "Price" (di dalam E16)
E21. BusinessObject "Contract"
E22. BusinessObject "Customer signature" (di dalam E21)
E23. BusinessProcess "Schedule" (di dalam E16)
E24. ApplicationService "CRM"
E25. ApplicationService "ERP"

Hubungan:
R1. Triggering dari E11 ke E12
R2. Triggering dari E12 ke E17
R3. Triggering dari E13 ke E14
R4. Access dengan accessType=Write dari E13 ke E21
R5. Triggering dari E14 ke E15
R6. Access dengan accessType=Read dari E14 ke E21
R7. Access dengan accessType=Write dari E14 ke E22
R8. Triggering dari E17 ke E9
R9. Triggering dari E17 ke E16
R10. Triggering dari E18 ke E13
R11. Serving dari E25 ke E16
R12. Serving dari E25 ke E24
R13. Serving dari E24 ke E12
R14. Triggering dari E9 ke E18
R15. Triggering dari E16 ke E18
R16. Flow dari E19 ke E20
R17. Flow dari E19 ke E23
R18. Flow dari E23 ke E20
R19. Assignment dari E1 ke E12
R20. Assignment dari E3 ke E16
R21. Assignment dari E10 ke E14
R22. Assignment dari E4 ke E13
R23. Assignment dari E2 ke E9
