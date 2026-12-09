Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 21 elemen dan 27 hubungan.
Judul: Layered view

Elemen:
E1. Container "Actors"
E2. BusinessActor "Customer" (di dalam E1)
E3. Container "External business services"
E4. BusinessService "Develop contract service" (di dalam E3)
E5. BusinessService "Order registration service" (di dalam E3)
E6. BusinessService "Invoicing service" (di dalam E3)
E7. BusinessService "Delivery service" (di dalam E3)
E8. BusinessService "Order information service" (di dalam E3)
E9. Container "Internal business services"
E10. BusinessService "Customer approval service" (di dalam E9)
E11. BusinessService "Customer risk assessment service" (di dalam E9)
E12. Container "Business processes"
E13. BusinessProcess "Develop contract" (di dalam E12)
E14. BusinessProcess "Register order" (di dalam E12)
E15. BusinessProcess "Track customer order" (di dalam E12)
E16. BusinessProcess "Process customer order" (di dalam E12)
E17. Container "Applications"
E18. ApplicationComponent "CRM system" (di dalam E17)
E19. ApplicationComponent "ERP application" (di dalam E17)
E20. ApplicationComponent "Customer order monitoring application" (di dalam E17)
E21. ApplicationComponent "EAI bus" (di dalam E17)

Hubungan:
R1. Serving dari E10 ke E4
R2. Serving dari E11 ke E4
R3. Serving dari E4 ke E2
R4. Serving dari E5 ke E2
R5. Serving dari E6 ke E2
R6. Serving dari E7 ke E2
R7. Serving dari E8 ke E2
R8. Realization dari E13 ke E4
R9. Serving dari E14 ke E11
R10. Realization dari E14 ke E5
R11. Triggering dari E14 ke E16
R12. Flow dari E14 ke E15
R13. Realization dari E15 ke E8
R14. Flow dari E16 ke E15
R15. Flow dari E18 ke E21
R16. Serving dari E18 ke E14
R17. Serving dari E18 ke E13
R18. Serving dari E18 ke E10
R19. Serving dari E18 ke E11
R20. Serving dari E18 ke E16
R21. Serving dari E19 ke E16
R22. Flow dari E19 ke E21
R23. Flow dari E21 ke E19
R24. Flow dari E21 ke E20
R25. Flow dari E21 ke E18
R26. Flow dari E20 ke E21
R27. Serving dari E20 ke E15
