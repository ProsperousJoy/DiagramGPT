Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 13 relationships.
Title: Process customer order_new

Elements:
E1. BusinessActor "Production center"
E2. BusinessProcess "Process customer order"
E3. BusinessProcess "Check availability" (inside E2)
E4. BusinessProcess "Create production order" (inside E2)
E5. BusinessProcess "Create shipping order" (inside E2)
E6. BusinessProcess "Update customer order" (inside E2)
E7. BusinessEvent "Customer order registered"
E8. BusinessObject "Shipping order data"
E9. BusinessObject "Inventory data"
E10. BusinessObject "Production order data"
E11. BusinessObject "Customer order data"
E12. BusinessObject "Distributor data"
E13. BusinessEvent "Customer order update"

Relationships:
R1. Access with accessType=Write from E3 to E9
R2. Triggering from E3 to E4
R3. Access with accessType=Write from E3 to E11
R4. Access with accessType=Write from E5 to E8
R5. Access with accessType=Read from E5 to E11
R6. Triggering from E5 to E6
R7. Access with accessType=Read from E4 to E11
R8. Access with accessType=Write from E4 to E10
R9. Triggering from E4 to E5
R10. Triggering from E6 to E13
R11. Access with accessType=Write from E6 to E11
R12. Triggering from E7 to E2
R13. Assignment from E1 to E2
