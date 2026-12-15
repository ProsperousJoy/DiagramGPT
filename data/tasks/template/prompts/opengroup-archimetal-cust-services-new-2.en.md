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
R1. Realization from E8 to E3
R2. Realization from E9 to E4
R3. Realization from E10 to E5
R4. Realization from E7 to E2
R5. Serving from E3 to E1
R6. Serving from E4 to E1
R7. Serving from E5 to E1
R8. Serving from E6 to E1
R9. Serving from E2 to E1
R10. Realization from E11 to E6
R11. Assignment from E12 to E7
R12. Assignment from E12 to E8
R13. Assignment from E12 to E9
R14. Assignment from E12 to E10
R15. Assignment from E13 to E11
