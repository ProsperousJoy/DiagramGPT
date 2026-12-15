Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 21 elemen dan 26 hubungan.
Judul: Actor Cooperation view

Elemen:
E1. BusinessActor "Archisurance"
E2. BusinessActor "Front Office" (di dalam E1)
E3. BusinessRole "Customer"
E4. BusinessInterface "phone"
E5. BusinessActor "Customer Relations" (di dalam E2)
E6. BusinessActor "Intermediary Relations" (di dalam E2)
E7. BusinessInterface "phone"
E8. BusinessRole "Intermediary"
E9. BusinessInterface "e-mail"
E10. BusinessInterface "GIM"
E11. BusinessActor "Document Processing SSC" (di dalam E1)
E12. BusinessCollaboration "collaboration"
E13. BusinessRole "Customer's Bank"
E14. BusinessInterface "mail"
E15. BusinessActor "Back Office" (di dalam E1)
E16. BusinessActor "Home & Away" (di dalam E15)
E17. BusinessActor "Car" (di dalam E15)
E18. BusinessActor "Legal Aid" (di dalam E15)
E19. BusinessActor "HRM" (di dalam E1)
E20. BusinessActor "Product Development" (di dalam E1)
E21. BusinessActor "Finance" (di dalam E1)

Hubungan:
R1. Aggregation dari E12 ke E11
R2. Aggregation dari E12 ke E13
R3. Flow dari E13 ke E21 "confirmation"
R4. Serving dari E14 ke E3 "write"
R5. Association dari E14 ke E11
R6. Serving dari E7 ke E8
R7. Association dari E7 ke E6
R8. Serving dari E10 ke E8
R9. Association dari E10 ke E6
R10. Flow dari E19 ke E15
R11. Flow dari E20 ke E15
R12. Flow dari E21 ke E15 "confirm"
R13. Flow dari E21 ke E13 "payment"
R14. Flow dari E11 ke E5 "Claim form (electronic)"
R15. Flow dari E11 ke E15 "electronic contracts"
R16. Flow dari E11 ke E6 "Electronic Contracts"
R17. Flow dari E5 ke E11 "claim form (paper)"
R18. Association dari E5 ke E4
R19. Flow dari E6 ke E11 "Intermediary Contracts"
R20. Flow dari E15 ke E20
R21. Flow dari E15 ke E21 "payment order"
R22. Flow dari E15 ke E19
R23. Flow dari E15 ke E11 "paper contracts"
R24. Serving dari E9 ke E3 "write"
R25. Association dari E9 ke E5
R26. Serving dari E4 ke E3 "call"
