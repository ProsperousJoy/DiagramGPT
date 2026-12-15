Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 9 relationships.
Title: Inform customer

Elements:
E1. BusinessService "Order information service"
E2. BusinessProcess "Inform customer on order"
E3. BusinessEvent "Bulk ordrer feedback"
E4. BusinessRole "DC Benelux"
E5. BusinessProcess "Update customer order" (inside E2)
E6. BusinessProcess "Inform customer" (inside E2)
E7. BusinessObject "Bulk order data"
E8. BusinessObject "Order data"
E9. BusinessObject "Customer data"

Relationships:
R1. Triggering from E3 to E2
R2. Association from E3 to E7
R3. Realization from E2 to E1
R4. Triggering from E5 to E6
R5. Access with accessType=Write from E5 to E8
R6. Access with accessType=Write from E5 to E7
R7. Access with accessType=Write from E6 to E8
R8. Access with accessType=Write from E6 to E9
R9. Assignment from E4 to E2
