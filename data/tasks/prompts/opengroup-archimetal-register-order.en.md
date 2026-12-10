Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 14 relationships.
Title: Register order

Elements:
E1. BusinessRole "DC Benelux"
E2. BusinessService "Order registration service"
E3. BusinessProcess "Register order"
E4. BusinessProcess "Create order" (inside E3)
E5. BusinessProcess "Verify total exposure to customer" (inside E3)
E6. BusinessProcess "Accept order" (inside E3)
E7. BusinessProcess "Inform customer" (inside E3)
E8. BusinessEvent "Customer order"
E9. BusinessObject "Product data"
E10. BusinessObject "Order data"
E11. BusinessObject "Customer data"
E12. BusinessObject "Shipping order data"
E13. BusinessObject "Credit risk policy"
E14. BusinessObject "Customer credit profile"

Relationships:
R1. Realization from E3 to E2
R2. Triggering from E5 to E6
R3. Access with accessType=Write from E5 to E13
R4. Access with accessType=Write from E5 to E11
R5. Access with accessType=Write from E5 to E10
R6. Access with accessType=Write from E7 to E11
R7. Triggering from E4 to E5
R8. Access with accessType=Write from E4 to E9
R9. Access with accessType=Write from E4 to E11
R10. Triggering from E6 to E7
R11. Access with accessType=Write from E6 to E12
R12. Access with accessType=Write from E6 to E10
R13. Composition from E11 to E14
R14. Triggering from E8 to E3
