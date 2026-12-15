Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 31 elements and 31 relationships.
Title: UnifiedLayer

Elements:
E1. BusinessActor "Hospital"
E2. BusinessRole "Healthcare Worker"
E3. BusinessService "Meal order submission Service"
E4. BusinessInterface "WebApp"
E5. BusinessFunction "Handling Hospital Catering"
E6. BusinessProcess "Handling Hospital Catering"
E7. BusinessProcess "Handle Hospital Meal Order Process" (inside E6)
E8. BusinessProcess "Order Preparation Process" (inside E6)
E9. BusinessEvent "Hospital Requests New Order"
E10. BusinessProcess "Filter for current patient" (inside E7)
E11. BusinessProcess "Start the meal order" (inside E7)
E12. BusinessProcess "Get offered menu" (inside E7)
E13. BusinessProcess "Order Submission Process" (inside E7)
E14. BusinessProcess "Get Order" (inside E8)
E15. BusinessProcess "Preparation Planning" (inside E8)
E16. BusinessProcess "Preparation" (inside E8)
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
E27. ApplicationFunction "Order Management" (inside E25)
E28. ApplicationFunction "Menu Evaluator" (inside E25)
E29. ApplicationFunction "Customer Management" (inside E26)
E30. ApplicationFunction "Inventory Management" (inside E26)
E31. DataObject "Order"

Relationships:
R1. Assignment from E4 to E3
R2. Serving from E3 to E2
R3. Serving from E9 to E7
R4. Serving from E5 to E1
R5. Composition from E5 to E6
R6. Assignment from E1 to E2
R7. Composition from E25 to E21
R8. Realization from E25 to E19
R9. Realization from E25 to E20
R10. Composition from E25 to E22
R11. Realization from E25 to E18
R12. Access with accessType=ReadWrite from E27 to E31
R13. Composition from E26 to E23
R14. Assignment from E22 to E20
R15. Serving from E18 to E13
R16. Serving from E18 to E14
R17. Serving from E19 to E12
R18. Realization from E31 to E17
R19. Serving from E24 to E26
R20. Serving from E20 to E10
R21. Assignment from E21 to E19
R22. Assignment from E21 to E18
R23. Serving from E23 to E28
R24. Realization from E7 to E3
R25. Triggering from E11 to E12
R26. Triggering from E10 to E13
R27. Access with accessType=Write from E13 to E17
R28. Triggering from E12 to E10
R29. Access with accessType=Read from E14 to E17
R30. Triggering from E14 to E15
R31. Triggering from E15 to E16
