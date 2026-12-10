Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 25 elemen dan 23 hubungan.
Judul: 02. Order-to-contract

Elemen:
E1. BusinessRole "Sales representative"
E2. BusinessRole "Credit specialist"
E3. BusinessRole "Manufacturing engineer"
E4. BusinessCollaboration "Business Collaboration"
E5. BusinessRole "Account manager" (di dalam E4)
E6. BusinessRole "Sales manager" (di dalam E4)
E7. BusinessRole "Customer representative"
E8. BusinessProcess "Evaluate customer credit"
E9. BusinessRole "Proposal specialist" (di dalam E4)
E10. BusinessRole "Production manager" (di dalam E4)
E11. BusinessProcess "Accept proposal"
E12. BusinessEvent "Contract in place"
E13. BusinessProcess "Develop approved proposal"
E14. BusinessEvent "New order received"
E15. BusinessProcess "Enter order"
E16. BusinessProcess "Plan order"
E17. AndJunction "Junction"
E18. AndJunction "Junction"
E19. BusinessProcess "Design" (di dalam E16)
E20. BusinessProcess "Price" (di dalam E16)
E21. BusinessObject "Contract"
E22. BusinessObject "Customer signature" (di dalam E21)
E23. BusinessProcess "Schedule" (di dalam E16)
E24. ApplicationService "CRM"
E25. ApplicationService "ERP"

Hubungan:
R1. Triggering dari E14 ke E15
R2. Triggering dari E15 ke E18
R3. Triggering dari E8 ke E17
R4. Triggering dari E18 ke E8
R5. Triggering dari E18 ke E16
R6. Triggering dari E16 ke E17
R7. Flow dari E19 ke E20
R8. Flow dari E19 ke E23
R9. Flow dari E23 ke E20
R10. Triggering dari E13 ke E11
R11. Access dengan accessType=Write dari E13 ke E21
R12. Access dengan accessType=Read dari E11 ke E21
R13. Access dengan accessType=Write dari E11 ke E22
R14. Triggering dari E11 ke E12
R15. Triggering dari E17 ke E13
R16. Serving dari E24 ke E15
R17. Serving dari E25 ke E24
R18. Serving dari E25 ke E16
R19. Assignment dari E1 ke E15
R20. Assignment dari E3 ke E16
R21. Assignment dari E7 ke E11
R22. Assignment dari E4 ke E13
R23. Assignment dari E2 ke E8
