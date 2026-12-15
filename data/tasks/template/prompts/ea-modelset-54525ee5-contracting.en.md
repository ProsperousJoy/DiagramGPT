Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 16 relationships.
Title: Contracting

Elements:
E1. BusinessService "Develop contract service"
E2. BusinessRole "DC Benelux"
E3. BusinessProcess "Develop contract"
E4. BusinessProcess "Register customer" (inside E3)
E5. BusinessProcess "Evaluate credit risk" (inside E3)
E6. BusinessProcess "Define pricing policy" (inside E3)
E7. BusinessProcess "Accept proposal" (inside E3)
E8. BusinessProcess "Send to customer" (inside E3)
E9. BusinessEvent "Inquiry"
E10. BusinessObject "Credit risk policy"
E11. BusinessObject "Contract data"
E12. BusinessObject "Customer credit profile"
E13. BusinessObject "Customer data"
E14. BusinessObject "Pricing policy"
E15. Representation "Contract"

Relationships:
R1. Realization from E3 to E1
R2. Triggering from E4 to E5
R3. Access with accessType=Write from E4 to E13
R4. Access with accessType=Read from E5 to E10
R5. Triggering from E5 to E6
R6. Access with accessType=Write from E5 to E12
R7. Access with accessType=Read from E6 to E14
R8. Triggering from E6 to E7
R9. Access with accessType=Write from E6 to E13
R10. Triggering from E7 to E8
R11. Access with accessType=Read from E7 to E13
R12. Access with accessType=Write from E8 to E11
R13. Access with accessType=Read from E8 to E13
R14. Triggering from E9 to E3
R15. Realization from E15 to E11
R16. Composition from E13 to E12
