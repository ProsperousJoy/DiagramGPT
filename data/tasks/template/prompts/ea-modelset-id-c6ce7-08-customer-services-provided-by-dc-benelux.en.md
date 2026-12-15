Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 10 relationships.
Title: 08 Customer Services Provided by DC Benelux

Elements:
E1. BusinessActor "Customer"
E2. BusinessService "Develop Contract Service"
E3. BusinessService "Order Registration Service"
E4. BusinessService "Order Information Service"
E5. BusinessService "Invoicing Service"
E6. BusinessService "Delivery Service"
E7. BusinessActor "DC Benelux (Belgium)"
E8. BusinessProcess "Develop Contract" (inside E7)
E9. BusinessProcess "Register Order" (inside E7)
E10. BusinessProcess "Inform Customer on Order" (inside E7)
E11. BusinessProcess "Invoicing" (inside E7)
E12. BusinessProcess "Shipping" (inside E7)

Relationships:
R1. Serving from E6 to E1
R2. Serving from E2 to E1
R3. Serving from E5 to E1
R4. Serving from E4 to E1
R5. Serving from E3 to E1
R6. Realization from E8 to E2
R7. Realization from E10 to E4
R8. Realization from E11 to E5
R9. Realization from E9 to E3
R10. Realization from E12 to E6
