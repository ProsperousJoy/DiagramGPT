Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 15 relationships.
Title: Generated View for Software Requirement

Elements:
E1. BusinessObject "Customers"
E2. BusinessRole "Customer Business Role"
E3. BusinessObject "Delivery"
E4. BusinessObject "Invoice"
E5. BusinessObject "Request for Quote"
E6. Requirement "Software Requirement"
E7. BusinessObject "Order line"
E8. BusinessObject "Product"
E9. BusinessObject "Business Object"
E10. Constraint "Software Constraint"
E11. Contract "Contract"
E12. Goal "Product Goal"
E13. BusinessEvent "Succesful Transaction Event"

Relationships:
R1. Composition from E6 to E10
R2. Influence from E12 to E6
R3. Realization from E13 to E12
R4. Specialization from E11 to E9
R5. Composition from E9 to E5
R6. Association from E3 to E5
R7. Association from E4 to E1
R8. Association from E4 to E5
R9. Association from E8 to E7
R10. Association from E5 to E1
R11. Composition from E5 to E7
R12. Access with accessType=Write from E2 to E9
R13. Triggering from E2 to E13
R14. Influence from E2 to E6
R15. Influence from E2 to E10
