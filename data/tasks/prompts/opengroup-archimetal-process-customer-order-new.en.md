Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 14 relationships.
Title: Process customer order_new

Elements:
E1. BusinessProcess "Process customer order"
E2. BusinessEvent "Customer order registered"
E3. BusinessProcess "Check availability" (inside E1)
E4. BusinessProcess "Create production order" (inside E1)
E5. BusinessProcess "Create shipping order" (inside E1)
E6. BusinessProcess "Update customer order" (inside E1)
E7. BusinessActor "Production center"
E8. BusinessObject "Shipping order data"
E9. BusinessObject "Inventory data"
E10. BusinessObject "Production order data"
E11. BusinessObject "Customer order data"
E12. BusinessObject "Distributor data"
E13. BusinessEvent "Customer order update"

Relationships:
R1. Access with accessType=Write from E6 to E11
R2. Triggering from E6 to E13
R3. Triggering from E4 to E5
R4. Access with accessType=Read from E4 to E11
R5. Access with accessType=Write from E4 to E10
R6. Triggering from E5 to E6
R7. Access with accessType=Read from E5 to E11
R8. Access with accessType=Write from E5 to E8
R9. Access with accessType=Write from E5 to E12
R10. Triggering from E3 to E4
R11. Access with accessType=Write from E3 to E11
R12. Access with accessType=Write from E3 to E9
R13. Triggering from E2 to E1
R14. Assignment from E7 to E1
