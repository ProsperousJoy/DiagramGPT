Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 19 relationships.
Title: Evaluate credit risk

Elements:
E1. BusinessService "Customer risk assessment service"
E2. BusinessActor "HQ"
E3. BusinessRole "DC Benelux"
E4. BusinessProcess "Evaluate credit risk"
E5. BusinessEvent "New customer registered"
E6. BusinessProcess "Create customer credit profile" (inside E4)
E7. BusinessProcess "Initial profile assessment" (inside E4)
E8. BusinessProcess "Approve assessment" (inside E4)
E9. BusinessProcess "Approve customer" (inside E4)
E10. BusinessProcess "Define credit limit" (inside E4)
E11. BusinessProcess "Define payment terms" (inside E4)
E12. BusinessObject "Customer data"
E13. BusinessObject "Customer credit profile"
E14. BusinessObject "Assessment"
E15. BusinessObject "Credit risk policy"

Relationships:
R1. Triggering from E5 to E4
R2. Triggering from E10 to E11
R3. Access with accessType=Write from E10 to E15
R4. Access with accessType=Write from E10 to E13
R5. Triggering from E8 to E9
R6. Access with accessType=Write from E11 to E15
R7. Access with accessType=Write from E11 to E13
R8. Triggering from E6 to E7
R9. Access with accessType=Write from E6 to E12
R10. Triggering from E7 to E8
R11. Access with accessType=Write from E7 to E14
R12. Access with accessType=Write from E7 to E15
R13. Triggering from E9 to E10
R14. Access with accessType=Write from E9 to E12
R15. Composition from E13 to E14
R16. Composition from E12 to E13
R17. Assignment from E3 to E4
R18. Serving from E1 to E8
R19. Assignment from E2 to E1
