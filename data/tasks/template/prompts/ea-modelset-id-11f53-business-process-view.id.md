Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 25 hubungan.
Judul: Business Process View

Elemen:
E1. Representation "Claim Form"
E2. BusinessObject "Damage Claim"
E3. BusinessProcess "Handle Claim"
E4. BusinessProcess "Register" (di dalam E3)
E5. BusinessProcess "Accept" (di dalam E3)
E6. BusinessProcess "Valuate" (di dalam E3)
E7. BusinessProcess "Pay" (di dalam E3)
E8. BusinessEvent "Damage Occured"
E9. BusinessObject "Customer File"
E10. BusinessObject "Insurance Policy"
E11. BusinessProcess "Close Contract"
E12. BusinessEvent "Request for Insurance"
E13. BusinessInteraction "Formalise Request" (di dalam E11)
E14. BusinessProcess "Create Contract" (di dalam E11)
E15. BusinessInteraction "Check and Sign Contract" (di dalam E11)
E16. BusinessCollaboration "Negotiation"
E17. BusinessRole "Insurer"
E18. BusinessRole "Intermediary"
E19. BusinessRole "Customer"
E20. BusinessCollaboration "Contracting"

Hubungan:
R1. Triggering dari E19 ke E12
R2. Triggering dari E8 ke E4
R3. Aggregation dari E20 ke E17
R4. Aggregation dari E20 ke E18
R5. Aggregation dari E20 ke E19
R6. Assignment dari E20 ke E15
R7. Access dengan accessType=Read dari E5 ke E9 "read"
R8. Access dengan accessType=Read dari E5 ke E2 "read"
R9. Access dengan accessType=Write dari E5 ke E10 "read"
R10. Triggering dari E5 ke E6
R11. Access dengan accessType=Write dari E4 ke E9 "create/ update"
R12. Triggering dari E4 ke E5
R13. Access dengan accessType=Write dari E4 ke E2 "create/ update"
R14. Access dengan accessType=Write dari E6 ke E2 "crud"
R15. Triggering dari E6 ke E7
R16. Access dengan accessType=Write dari E7 ke E9 "update"
R17. Assignment dari E17 ke E14
R18. Triggering dari E12 ke E13
R19. Realization dari E1 ke E2
R20. Triggering dari E14 ke E15
R21. Triggering dari E13 ke E14
R22. Aggregation dari E16 ke E19
R23. Assignment dari E16 ke E13
R24. Aggregation dari E16 ke E18
R25. Aggregation dari E16 ke E17
