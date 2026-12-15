Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 10 relationships.
Title: Cust. services

Elements:
E1. BusinessActor "Customer"
E2. BusinessService "Order information service"
E3. BusinessService "Develop contract service"
E4. BusinessService "Order registration service"
E5. BusinessService "Invoicing service"
E6. BusinessService "Delivery service"
E7. BusinessActor "DC Benelux"
E8. BusinessProcess "Develop contract" (inside E7)
E9. BusinessProcess "Register order" (inside E7)
E10. BusinessProcess "Inform customer on order" (inside E7)
E11. BusinessProcess "Invoicing" (inside E7)
E12. BusinessProcess "Shipping" (inside E7)

Relationships:
R1. Serving from E4 to E1
R2. Serving from E5 to E1
R3. Serving from E6 to E1
R4. Serving from E2 to E1
R5. Serving from E3 to E1
R6. Realization from E9 to E4
R7. Realization from E8 to E3
R8. Realization from E11 to E5
R9. Realization from E12 to E6
R10. Realization from E10 to E2
