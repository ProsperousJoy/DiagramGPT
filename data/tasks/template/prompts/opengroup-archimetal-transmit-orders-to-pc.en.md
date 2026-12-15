Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 7 relationships.
Title: Transmit orders to PC

Elements:
E1. BusinessRole "DC Benelux"
E2. BusinessProcess "Transmit orders"
E3. BusinessProcess "Create bulk order" (inside E2)
E4. BusinessProcess "Transmit to production" (inside E2)
E5. BusinessEvent "Day end"
E6. BusinessEvent "Bulk ordrer feedback"
E7. BusinessObject "Order data"
E8. BusinessObject "Bulk order data"

Relationships:
R1. Triggering from E3 to E4
R2. Access with accessType=Write from E3 to E7
R3. Access with accessType=Write from E3 to E8
R4. Access with accessType=Write from E4 to E8
R5. Triggering from E4 to E6
R6. Triggering from E5 to E2
R7. Association from E6 to E8
