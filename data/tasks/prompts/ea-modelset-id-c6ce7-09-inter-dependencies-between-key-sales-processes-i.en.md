Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 17 elements and 24 relationships.
Title: 09 Inter-Dependencies between Key Sales Processes in DC Benelux, PC, and HQ

Elements:
E1. BusinessActor "Customer"
E2. BusinessService "Develop Contract Service"
E3. BusinessService "Order Registration Service"
E4. BusinessService "Order Information Service"
E5. BusinessService "Invoicing Service"
E6. BusinessService "Delivery Service"
E7. BusinessProcess "Develop Contract"
E8. BusinessProcess "Register Order"
E9. BusinessProcess "Inform Customer on Order"
E10. BusinessProcess "Invoicing"
E11. BusinessProcess "Shipping"
E12. BusinessService "Customer Risk Assessment Service"
E13. BusinessProcess "Transmit Orders"
E14. BusinessActor "DC Benelux (Belgium)"
E15. BusinessActor "HQ (Luxembourg)"
E16. BusinessProcess "Process DC Order"
E17. BusinessActor "Production Center"

Relationships:
R1. Serving from E6 to E1
R2. Serving from E2 to E1
R3. Serving from E5 to E1
R4. Serving from E4 to E1
R5. Serving from E3 to E1
R6. Realization from E7 to E2
R7. Realization from E9 to E4
R8. Realization from E10 to E5
R9. Realization from E8 to E3
R10. Flow from E8 to E13
R11. Realization from E11 to E6
R12. Serving from E12 to E7
R13. Serving from E12 to E8
R14. Assignment from E15 to E12
R15. Assignment from E14 to E8
R16. Assignment from E14 to E11
R17. Assignment from E14 to E7
R18. Assignment from E14 to E10
R19. Assignment from E14 to E9
R20. Assignment from E14 to E13
R21. Flow from E13 to E9
R22. Flow from E13 to E16
R23. Flow from E16 to E13
R24. Assignment from E17 to E16
