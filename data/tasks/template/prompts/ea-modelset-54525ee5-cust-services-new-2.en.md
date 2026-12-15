Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 15 relationships.
Title: Cust. services_new

Elements:
E1. BusinessActor "Customer"
E2. BusinessService "Develop contract service"
E3. BusinessService "Order registration service"
E4. BusinessService "Invoicing service"
E5. BusinessService "Delivery service"
E6. BusinessService "Order information service"
E7. BusinessProcess "Develop contract"
E8. BusinessProcess "Register order"
E9. BusinessProcess "Invoicing"
E10. BusinessProcess "Shipping"
E11. BusinessProcess "Track customer order"
E12. BusinessActor "DC Benelux"
E13. BusinessActor "HQ"

Relationships:
R1. Assignment from E12 to E9
R2. Assignment from E12 to E7
R3. Assignment from E12 to E10
R4. Assignment from E12 to E8
R5. Assignment from E13 to E11
R6. Realization from E8 to E3
R7. Realization from E9 to E4
R8. Realization from E10 to E5
R9. Realization from E7 to E2
R10. Serving from E3 to E1
R11. Serving from E4 to E1
R12. Serving from E5 to E1
R13. Serving from E6 to E1
R14. Serving from E2 to E1
R15. Realization from E11 to E6
