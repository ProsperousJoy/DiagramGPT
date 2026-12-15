Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 19 elements and 20 relationships.
Title: Contracting_new

Elements:
E1. BusinessService "Customer risk assessment service"
E2. BusinessService "Develop contract service"
E3. BusinessActor "HQ"
E4. BusinessActor "DC Benelux"
E5. BusinessService "Customer approval service"
E6. BusinessProcess "Develop contract"
E7. BusinessProcess "Register customer" (inside E6)
E8. BusinessProcess "Approve customer data" (inside E6)
E9. BusinessProcess "Evaluate credit risk" (inside E6)
E10. BusinessProcess "Define pricing policy" (inside E6)
E11. BusinessProcess "Accept proposal" (inside E6)
E12. BusinessProcess "Send to customer" (inside E6)
E13. BusinessEvent "Inquiry"
E14. BusinessObject "Credit risk policy"
E15. BusinessObject "Customer data"
E16. BusinessObject "Customer credit profile"
E17. BusinessObject "Pricing policy"
E18. BusinessObject "Contract data"
E19. Representation "Contract"

Relationships:
R1. Realization from E6 to E2
R2. Triggering from E7 to E8
R3. Access with accessType=Read from E10 to E17
R4. Triggering from E10 to E11
R5. Access with accessType=Write from E10 to E15
R6. Triggering from E11 to E12
R7. Access with accessType=Read from E11 to E15
R8. Access with accessType=Write from E12 to E18
R9. Triggering from E8 to E9
R10. Access with accessType=Write from E8 to E15
R11. Triggering from E9 to E10
R12. Access with accessType=Write from E9 to E16
R13. Realization from E19 to E18
R14. Triggering from E13 to E6
R15. Composition from E15 to E16
R16. Serving from E5 to E8
R17. Serving from E1 to E9
R18. Assignment from E4 to E6
R19. Assignment from E3 to E5
R20. Assignment from E3 to E1
