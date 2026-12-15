Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 21 elements and 27 relationships.
Title: Layered view

Elements:
E1. Container "Actors"
E2. BusinessActor "Customer" (inside E1)
E3. Container "External business services"
E4. BusinessService "Develop contract service" (inside E3)
E5. BusinessService "Order registration service" (inside E3)
E6. BusinessService "Invoicing service" (inside E3)
E7. BusinessService "Delivery service" (inside E3)
E8. BusinessService "Order information service" (inside E3)
E9. Container "Internal business services"
E10. BusinessService "Customer approval service" (inside E9)
E11. BusinessService "Customer risk assessment service" (inside E9)
E12. Container "Business processes"
E13. BusinessProcess "Develop contract" (inside E12)
E14. BusinessProcess "Register order" (inside E12)
E15. BusinessProcess "Track customer order" (inside E12)
E16. BusinessProcess "Process customer order" (inside E12)
E17. Container "Applications"
E18. ApplicationComponent "CRM system" (inside E17)
E19. ApplicationComponent "ERP application" (inside E17)
E20. ApplicationComponent "Customer order monitoring application" (inside E17)
E21. ApplicationComponent "EAI bus" (inside E17)

Relationships:
R1. Serving from E4 to E2
R2. Serving from E5 to E2
R3. Serving from E6 to E2
R4. Serving from E7 to E2
R5. Serving from E8 to E2
R6. Realization from E13 to E4
R7. Flow from E14 to E15
R8. Triggering from E14 to E16
R9. Realization from E14 to E5
R10. Realization from E15 to E8
R11. Flow from E16 to E15
R12. Flow from E18 to E21
R13. Serving from E18 to E13
R14. Serving from E18 to E14
R15. Serving from E18 to E16
R16. Serving from E18 to E10
R17. Serving from E18 to E11
R18. Flow from E19 to E21
R19. Serving from E19 to E16
R20. Flow from E21 to E18
R21. Flow from E21 to E19
R22. Flow from E21 to E20
R23. Flow from E20 to E21
R24. Serving from E20 to E15
R25. Serving from E10 to E4
R26. Serving from E11 to E4
R27. Serving from E11 to E14
