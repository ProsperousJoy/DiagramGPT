Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 17 elements and 23 relationships.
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
E9. BusinessProcess "Inform customer on order"
E10. BusinessProcess "Invoicing"
E11. BusinessProcess "Shipping"
E12. BusinessService "Customer risk assessment service"
E13. BusinessProcess "Transmit orders"
E14. BusinessActor "DC Benelux"
E15. BusinessActor "HQ"
E16. BusinessProcess "Process DC order"
E17. BusinessActor "Production center"

Relationships:
R1. Serving from E3 to E1
R2. Serving from E5 to E1
R3. Serving from E6 to E1
R4. Serving from E4 to E1
R5. Serving from E2 to E1
R6. Realization from E8 to E3
R7. Flow from E8 to E13
R8. Realization from E7 to E2
R9. Flow from E13 to E16
R10. Flow from E13 to E9
R11. Realization from E10 to E5
R12. Realization from E11 to E6
R13. Flow from E16 to E13
R14. Serving from E12 to E8
R15. Serving from E12 to E7
R16. Realization from E9 to E4
R17. Assignment from E15 to E12
R18. Assignment from E14 to E7
R19. Assignment from E14 to E8
R20. Assignment from E14 to E13
R21. Assignment from E14 to E10
R22. Assignment from E14 to E11
R23. Assignment from E17 to E16
