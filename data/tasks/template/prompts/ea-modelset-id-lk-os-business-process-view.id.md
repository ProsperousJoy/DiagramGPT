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
R1. Access dengan accessType=Write dari E7 ke E9
R2. Access dengan accessType=Write dari E6 ke E2
R3. Triggering dari E6 ke E7
R4. Access dengan accessType=Write dari E4 ke E2
R5. Access dengan accessType=Write dari E4 ke E9
R6. Triggering dari E4 ke E5
R7. Access dengan accessType=Read dari E5 ke E9
R8. Access dengan accessType=Read dari E5 ke E2
R9. Access dengan accessType=Write dari E5 ke E10
R10. Triggering dari E5 ke E6
R11. Triggering dari E13 ke E14
R12. Triggering dari E14 ke E15
R13. Assignment dari E16 ke E13
R14. Aggregation dari E16 ke E17
R15. Aggregation dari E16 ke E18
R16. Aggregation dari E16 ke E19
R17. Triggering dari E12 ke E13
R18. Assignment dari E17 ke E14
R19. Assignment dari E20 ke E15
R20. Aggregation dari E20 ke E19
R21. Aggregation dari E20 ke E17
R22. Aggregation dari E20 ke E18
R23. Triggering dari E19 ke E12
R24. Triggering dari E8 ke E4
R25. Realization dari E1 ke E2
