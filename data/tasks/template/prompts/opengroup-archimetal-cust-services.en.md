Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 10 relationships.
Title: Cust. services

Elements:
E1. BusinessActor "Customer"
E2. BusinessService "Develop contract service"
E3. BusinessService "Order registration service"
E4. BusinessService "Order information service"
E5. BusinessService "Invoicing service"
E6. BusinessService "Delivery service"
E7. BusinessActor "DC Benelux"
E8. BusinessProcess "Develop contract" (inside E7)
E9. BusinessProcess "Register order" (inside E7)
E10. BusinessProcess "Inform customer on order" (inside E7)
E11. BusinessProcess "Invoicing" (inside E7)
E12. BusinessProcess "Shipping" (inside E7)

Relationships:
R1. Realization from E8 to E2
R2. Realization from E9 to E3
R3. Realization from E10 to E4
R4. Realization from E11 to E5
R5. Realization from E12 to E6
R6. Serving from E3 to E1
R7. Serving from E5 to E1
R8. Serving from E6 to E1
R9. Serving from E4 to E1
R10. Serving from E2 to E1
