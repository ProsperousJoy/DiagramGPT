Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 16 relationships.
Title: Processes interdependencies

Elements:
E1. BusinessActor "Customer"
E2. BusinessService "Develop contract service"
E3. BusinessService "Order registration service"
E4. BusinessService "Order information service"
E5. BusinessService "Invoicing service"
E6. BusinessService "Delivery service"
E7. BusinessProcess "Develop contract"
E8. BusinessProcess "Register order"
E9. BusinessProcess "Track customer order"
E10. BusinessProcess "Invoicing"
E11. BusinessProcess "Shipping"
E12. BusinessService "Customer risk assessment service"
E13. BusinessActor "HQ"
E14. BusinessProcess "Process customer order"
E15. BusinessActor "Production center"

Relationships:
R1. Serving from E4 to E1
R2. Assignment from E13 to E12
R3. Assignment from E13 to E9
R4. Assignment from E15 to E14
R5. Serving from E3 to E1
R6. Serving from E5 to E1
R7. Serving from E6 to E1
R8. Serving from E2 to E1
R9. Realization from E7 to E2
R10. Realization from E10 to E5
R11. Realization from E11 to E6
R12. Flow from E14 to E9
R13. Realization from E8 to E3
R14. Triggering from E8 to E14
R15. Flow from E8 to E9
R16. Realization from E9 to E4
