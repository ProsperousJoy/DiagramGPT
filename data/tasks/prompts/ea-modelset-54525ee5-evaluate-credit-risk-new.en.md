Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 6 relationships.
Title: Evaluate credit risk_new

Elements:
E1. BusinessRole "HQ"
E2. BusinessService "HQ customer assessment service"
E3. BusinessProcess "Evaluate credit risk"
E4. BusinessProcess "Create customer credit profile" (inside E3)
E5. BusinessProcess "Initial assessment" (inside E3)
E6. BusinessProcess "Approve customer" (inside E3)
E7. BusinessProcess "Define credit limit" (inside E3)
E8. BusinessProcess "Define payment terms" (inside E3)
E9. BusinessEvent "New customer registered"
E10. BusinessObject "Customer data"
E11. BusinessObject "Customer credit profile"
E12. BusinessObject "Credit risk policy"
E13. BusinessObject "Assessment"

Relationships:
R1. Triggering from E9 to E3
R2. Access with accessType=Write from E3 to E13
R3. Access with accessType=Read from E3 to E12
R4. Access with accessType=Write from E3 to E10
R5. Access with accessType=Write from E3 to E11
R6. Composition from E10 to E11
