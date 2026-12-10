Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 17 elements and 17 relationships.
Title: Business Cooperation View

Elements:
E1. BusinessRole "Customer"
E2. BusinessService "Customer Information Service"
E3. BusinessService "Claim Registration Service"
E4. BusinessService "Claims Payment Service"
E5. BusinessProcess "Handle Claim"
E6. BusinessProcess "Register" (inside E5)
E7. BusinessProcess "Accept" (inside E5)
E8. BusinessProcess "Valuate" (inside E5)
E9. BusinessProcess "Pay" (inside E5)
E10. BusinessService "Insurance Application Service"
E11. BusinessProcess "Close Contract"
E12. BusinessInteraction "Formalise Request" (inside E11)
E13. BusinessProcess "Create Contract" (inside E11)
E14. BusinessInteraction "Check and Sign Contract" (inside E11)
E15. ApplicationService "Claim InfoServ"
E16. ApplicationService "CIS"
E17. ApplicationService "Policy Creation Service"

Relationships:
R1. Realization from E11 to E10
R2. Triggering from E12 to E13
R3. Triggering from E13 to E14
R4. Triggering from E8 to E9
R5. Triggering from E7 to E8
R6. Realization from E7 to E2
R7. Realization from E9 to E4
R8. Triggering from E6 to E7
R9. Realization from E6 to E3
R10. Serving from E16 to E13
R11. Serving from E17 to E14
R12. Serving from E15 to E12
R13. Serving from E3 to E1
R14. Serving from E2 to E1
R15. Serving from E10 to E6
R16. Serving from E10 to E1
R17. Serving from E4 to E1
