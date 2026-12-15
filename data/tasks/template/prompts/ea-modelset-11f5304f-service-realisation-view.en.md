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
R1. Serving from E5 to E1
R2. Serving from E6 to E1
R3. Triggering from E8 to E9
R4. Realization from E8 to E4
R5. Realization from E8 to E3
R6. Serving from E4 to E1
R7. Serving from E2 to E1
R8. Triggering from E9 to E10
R9. Realization from E9 to E5
R10. Realization from E10 to E6
R11. Realization from E7 to E2
R12. Serving from E3 to E1
