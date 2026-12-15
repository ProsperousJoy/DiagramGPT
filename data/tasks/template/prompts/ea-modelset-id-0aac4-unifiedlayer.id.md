Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 31 elemen dan 31 hubungan.
Judul: UnifiedLayer

Elemen:
E1. BusinessActor "Hospital"
E2. BusinessRole "Healthcare Worker"
E3. BusinessService "Meal order submission Service"
E4. BusinessInterface "WebApp"
E5. BusinessFunction "Handling Hospital Catering"
E6. BusinessProcess "Handling Hospital Catering"
E7. BusinessProcess "Handle Hospital Meal Order Process" (di dalam E6)
E8. BusinessProcess "Order Preparation Process" (di dalam E6)
E9. BusinessEvent "Hospital Requests New Order"
E10. BusinessProcess "Filter for current patient" (di dalam E7)
E11. BusinessProcess "Start the meal order" (di dalam E7)
E12. BusinessProcess "Get offered menu" (di dalam E7)
E13. BusinessProcess "Order Submission Process" (di dalam E7)
E14. BusinessProcess "Get Order" (di dalam E8)
E15. BusinessProcess "Preparation Planning" (di dalam E8)
E16. BusinessProcess "Preparation" (di dalam E8)
E17. BusinessObject "Order"
E18. ApplicationService "Ordering service"
E19. ApplicationService "Menu Offering Service"
E20. ApplicationService "Filtering Service"
E21. ApplicationInterface "WebApp"
E22. ApplicationInterface "HTTP REST API's"
E23. ApplicationInterface "CRM HTTP REST APIs"
E24. ApplicationInterface "National Health System API"
E25. ApplicationComponent "Order manager"
E26. ApplicationComponent "CRM System"
E27. ApplicationFunction "Order Management" (di dalam E25)
E28. ApplicationFunction "Menu Evaluator" (di dalam E25)
E29. ApplicationFunction "Customer Management" (di dalam E26)
E30. ApplicationFunction "Inventory Management" (di dalam E26)
E31. DataObject "Order"

Hubungan:
R1. Assignment dari E4 ke E3
R2. Serving dari E3 ke E2
R3. Serving dari E9 ke E7
R4. Serving dari E5 ke E1
R5. Composition dari E5 ke E6
R6. Assignment dari E1 ke E2
R7. Composition dari E25 ke E21
R8. Realization dari E25 ke E19
R9. Realization dari E25 ke E20
R10. Composition dari E25 ke E22
R11. Realization dari E25 ke E18
R12. Access dengan accessType=ReadWrite dari E27 ke E31
R13. Composition dari E26 ke E23
R14. Assignment dari E22 ke E20
R15. Serving dari E18 ke E13
R16. Serving dari E18 ke E14
R17. Serving dari E19 ke E12
R18. Realization dari E31 ke E17
R19. Serving dari E24 ke E26
R20. Serving dari E20 ke E10
R21. Assignment dari E21 ke E19
R22. Assignment dari E21 ke E18
R23. Serving dari E23 ke E28
R24. Realization dari E7 ke E3
R25. Triggering dari E11 ke E12
R26. Triggering dari E10 ke E13
R27. Access dengan accessType=Write dari E13 ke E17
R28. Triggering dari E12 ke E10
R29. Access dengan accessType=Read dari E14 ke E17
R30. Triggering dari E14 ke E15
R31. Triggering dari E15 ke E16
