Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 4 relationships.
Title: Cust. services_new

Elements:
E1. BusinessRole "Customer"
E2. BusinessService "Develop contract service"
E3. BusinessService "Order registration service"
E4. BusinessService "Order information service"
E5. BusinessService "Invoicing service"
E6. BusinessService "Delivery service"
E7. BusinessProcess "Shipping"
E8. BusinessProcess "Develop contract"
E9. BusinessProcess "Register order"
E10. BusinessProcess "Transmit orders"
E11. BusinessProcess "Invoicing"
E12. BusinessRole "DC Benelux"

Relationships:
R1. Realization from E8 to E2
R2. Realization from E9 to E3
R3. Realization from E11 to E5
R4. Realization from E7 to E6
