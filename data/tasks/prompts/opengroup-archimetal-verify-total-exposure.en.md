Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 16 relationships.
Title: Verify total exposure

Elements:
E1. BusinessRole "HQ"
E2. BusinessProcess "Credit risk assessment"
E3. BusinessRole "DC Benelux"
E4. BusinessService "Customer risk assessment service"
E5. BusinessProcess "Verify total exposure to customer"
E6. BusinessProcess "Analyze exposure" (inside E5)
E7. BusinessProcess "Initial assessment" (inside E5)
E8. BusinessProcess "Approve credit risk assessment" (inside E5)
E9. BusinessProcess "Approve credit" (inside E5)
E10. BusinessEvent "New customer order"
E11. BusinessObject "Customer data"
E12. BusinessObject "Customer credit profile"
E13. BusinessObject "Order data"
E14. BusinessObject "Order assessment"
E15. BusinessObject "Credit risk policy"

Relationships:
R1. Triggering from E10 to E5
R2. Access with accessType=Write from E9 to E14
R3. Access with accessType=Write from E9 to E12
R4. Triggering from E7 to E8
R5. Access with accessType=Write from E7 to E14
R6. Access with accessType=Write from E7 to E15
R7. Triggering from E6 to E7
R8. Access with accessType=Write from E6 to E11
R9. Access with accessType=Write from E6 to E13
R10. Triggering from E8 to E9
R11. Serving from E8 to E4
R12. Composition from E13 to E14
R13. Composition from E11 to E12
R14. Realization from E2 to E4
R15. Assignment from E3 to E5
R16. Assignment from E1 to E2
