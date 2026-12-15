Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 12 relationships.
Title: Service Realisation View

Elements:
E1. BusinessRole "Customer"
E2. BusinessService "Insurance Application Service"
E3. BusinessService "Claim Registration Service"
E4. BusinessService "Claims Payment Service"
E5. BusinessService "Customer Information Service"
E6. BusinessService "Premium Payment Service"
E7. BusinessProcess "Close Contract"
E8. BusinessProcess "Handle Claim"
E9. BusinessProcess "Inform Customer"
E10. BusinessProcess "Collect Premium"

Relationships:
R1. Triggering from E8 to E9
R2. Realization from E8 to E4
R3. Realization from E8 to E3
R4. Triggering from E9 to E10
R5. Realization from E9 to E5
R6. Realization from E7 to E2
R7. Realization from E10 to E6
R8. Serving from E3 to E1
R9. Serving from E2 to E1
R10. Serving from E5 to E1
R11. Serving from E4 to E1
R12. Serving from E6 to E1
