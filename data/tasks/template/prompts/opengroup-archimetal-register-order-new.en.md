Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 15 relationships.
Title: Register order_new

Elements:
E1. BusinessService "Order registration service"
E2. BusinessActor "DC Benelux"
E3. BusinessProcess "Register order"
E4. BusinessProcess "Create order" (inside E3)
E5. BusinessProcess "Verify total exposure to customer" (inside E3)
E6. BusinessProcess "Accept order" (inside E3)
E7. BusinessEvent "Customer order"
E8. BusinessEvent "Customer order update"
E9. BusinessObject "Product data"
E10. BusinessObject "Order data"
E11. BusinessObject "Customer data"
E12. BusinessObject "Shipping order data"
E13. BusinessObject "Credit risk policy"
E14. BusinessObject "Customer credit profile"
E15. BusinessProcess "Track customer order"

Relationships:
R1. Realization from E3 to E1
R2. Triggering from E4 to E5
R3. Access with accessType=Write from E4 to E9
R4. Access with accessType=Write from E4 to E11
R5. Access with accessType=Write from E4 to E10
R6. Triggering from E5 to E6
R7. Access with accessType=Write from E5 to E11
R8. Access with accessType=Write from E5 to E13
R9. Access with accessType=Write from E6 to E10
R10. Access with accessType=Write from E6 to E12
R11. Triggering from E6 to E8
R12. Composition from E11 to E14
R13. Triggering from E7 to E3
R14. Triggering from E8 to E15
R15. Assignment from E2 to E3
