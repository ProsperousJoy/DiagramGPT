Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 12 relationships.
Title: Process DC orders

Elements:
E1. BusinessProcess "Process DC order"
E2. BusinessProcess "Register DC order" (inside E1)
E3. BusinessProcess "Check availability" (inside E1)
E4. BusinessProcess "Create production order" (inside E1)
E5. BusinessProcess "Create shipping order" (inside E1)
E6. BusinessProcess "Update DC order" (inside E1)
E7. BusinessProcess "Inform DCs" (inside E1)
E8. BusinessRole "PC"
E9. BusinessObject "Inventory data"
E10. BusinessObject "Bulk order data"
E11. BusinessObject "DC order data"
E12. Representation "EDI"
E13. BusinessObject "Production order data"
E14. BusinessObject "Distributor data"
E15. BusinessObject "Shipping order data"

Relationships:
R1. Access with accessType=Write from E3 to E11
R2. Access with accessType=Write from E3 to E9
R3. Access with accessType=Write from E2 to E10
R4. Triggering from E2 to E3
R5. Access with accessType=Write from E2 to E14
R6. Access with accessType=Write from E5 to E15
R7. Triggering from E5 to E6
R8. Access with accessType=Write from E4 to E13
R9. Triggering from E4 to E5
R10. Access with accessType=Write from E6 to E11
R11. Triggering from E6 to E7
R12. Realization from E12 to E10
