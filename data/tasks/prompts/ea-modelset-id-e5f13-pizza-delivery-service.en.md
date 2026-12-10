Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 21 elements and 21 relationships.
Title: pizza-delivery-service

Elements:
E1. BusinessService "Pizza Delivery Service"
E2. BusinessProcess "Dough Making Process" (inside E1)
E3. BusinessProcess "Order Taking Process" (inside E1)
E4. BusinessProcess "Pizza Delivery Process" (inside E1)
E5. BusinessProcess "Cooking Process" (inside E1)
E6. BusinessRole "Pizza Cook Role" (inside E1)
E7. BusinessRole "Pizza Delivery Role" (inside E1)
E8. BusinessRole "Cash Register Role" (inside E1)
E9. Contract "Customer Order" (inside E1)
E10. BusinessCollaboration "Order Taking Collaboration" (inside E1)
E11. BusinessCollaboration "Delivery and Payment Collaboration" (inside E1)
E12. BusinessRole "Customer Role" (inside E1)
E13. Product "Pizza" (inside E1)
E14. Product "Bread Sticks" (inside E1)
E15. Product "Salad" (inside E1)
E16. Product "Chicken Wings" (inside E1)
E17. BusinessObject "Menu" (inside E1)
E18. Artifact "Bread Sticks Description" (inside E17)
E19. Artifact "Salad Description" (inside E17)
E20. Artifact "Chicken Wings Description" (inside E17)
E21. Artifact "Pizza Menu Item Description" (inside E17)

Relationships:
R1. Access with accessType=Write from E3 to E9
R2. Triggering from E3 to E5
R3. Assignment from E7 to E4
R4. Assignment from E6 to E5
R5. Assignment from E6 to E2
R6. Flow from E2 to E13
R7. Flow from E2 to E5
R8. Flow from E2 to E14
R9. Flow from E5 to E13
R10. Flow from E5 to E4
R11. Flow from E5 to E16
R12. Flow from E5 to E14
R13. Assignment from E8 to E3
R14. Aggregation from E11 to E7
R15. Aggregation from E11 to E12
R16. Aggregation from E10 to E8
R17. Aggregation from E10 to E12
R18. Association from E14 to E18
R19. Association from E13 to E21
R20. Association from E15 to E19
R21. Association from E16 to E20
