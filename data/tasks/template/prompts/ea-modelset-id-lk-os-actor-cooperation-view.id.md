Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 19 hubungan.
Judul: Actor Cooperation view

Elemen:
E1. BusinessActor "Archisurance"
E2. BusinessActor "Front Office" (di dalam E1)
E3. BusinessRole "Customer"
E4. BusinessInterface "phone"
E5. BusinessActor "Customer Relations" (di dalam E2)
E6. BusinessActor "Intermediary Relations" (di dalam E2)
E7. BusinessRole "Intermediary"
E8. BusinessInterface "e-mail"
E9. BusinessInterface "GIM"
E10. BusinessActor "Document Processing SSC" (di dalam E1)
E11. BusinessCollaboration "collaboration"
E12. BusinessRole "Customer's Bank"
E13. BusinessInterface "mail"
E14. BusinessActor "Back Office" (di dalam E1)
E15. BusinessActor "Home & Away" (di dalam E14)
E16. BusinessActor "Car" (di dalam E14)
E17. BusinessActor "Legal Aid" (di dalam E14)
E18. BusinessActor "HRM" (di dalam E1)
E19. BusinessActor "Product Development" (di dalam E1)
E20. BusinessActor "Finance" (di dalam E1)

Hubungan:
R1. Flow dari E14 ke E20
R2. Flow dari E14 ke E10
R3. Flow dari E14 ke E19
R4. Flow dari E14 ke E18
R5. Association dari E5 ke E4
R6. Flow dari E5 ke E10
R7. Flow dari E10 ke E6
R8. Flow dari E12 ke E20
R9. Aggregation dari E11 ke E12
R10. Aggregation dari E11 ke E10
R11. Serving dari E4 ke E3
R12. Association dari E4 ke E6
R13. Serving dari E4 ke E7
R14. Association dari E8 ke E5
R15. Serving dari E8 ke E3
R16. Association dari E9 ke E6
R17. Serving dari E9 ke E7
R18. Association dari E13 ke E10
R19. Serving dari E13 ke E3
