Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 21 elemen dan 21 hubungan.
Judul: pizza-delivery-service

Elemen:
E1. BusinessService "Pizza Delivery Service"
E2. BusinessProcess "Dough Making Process" (di dalam E1)
E3. BusinessProcess "Order Taking Process" (di dalam E1)
E4. BusinessProcess "Pizza Delivery Process" (di dalam E1)
E5. BusinessProcess "Cooking Process" (di dalam E1)
E6. BusinessRole "Pizza Cook Role" (di dalam E1)
E7. BusinessRole "Pizza Delivery Role" (di dalam E1)
E8. BusinessRole "Cash Register Role" (di dalam E1)
E9. Contract "Customer Order" (di dalam E1)
E10. BusinessCollaboration "Order Taking Collaboration" (di dalam E1)
E11. BusinessCollaboration "Delivery and Payment Collaboration" (di dalam E1)
E12. BusinessRole "Customer Role" (di dalam E1)
E13. Product "Pizza" (di dalam E1)
E14. Product "Bread Sticks" (di dalam E1)
E15. Product "Salad" (di dalam E1)
E16. Product "Chicken Wings" (di dalam E1)
E17. BusinessObject "Menu" (di dalam E1)
E18. Artifact "Bread Sticks Description" (di dalam E17)
E19. Artifact "Salad Description" (di dalam E17)
E20. Artifact "Chicken Wings Description" (di dalam E17)
E21. Artifact "Pizza Menu Item Description" (di dalam E17)

Hubungan:
R1. Access dengan accessType=Write dari E3 ke E9
R2. Triggering dari E3 ke E5
R3. Assignment dari E7 ke E4
R4. Assignment dari E6 ke E5
R5. Assignment dari E6 ke E2
R6. Flow dari E2 ke E13
R7. Flow dari E2 ke E5
R8. Flow dari E2 ke E14
R9. Flow dari E5 ke E13
R10. Flow dari E5 ke E4
R11. Flow dari E5 ke E16
R12. Flow dari E5 ke E14
R13. Assignment dari E8 ke E3
R14. Aggregation dari E11 ke E7
R15. Aggregation dari E11 ke E12
R16. Aggregation dari E10 ke E8
R17. Aggregation dari E10 ke E12
R18. Association dari E14 ke E18
R19. Association dari E13 ke E21
R20. Association dari E15 ke E19
R21. Association dari E16 ke E20
