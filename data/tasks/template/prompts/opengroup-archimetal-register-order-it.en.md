Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 18 relationships.
Title: Register order_IT

Elements:
E1. BusinessService "Order registration service"
E2. BusinessProcess "Register order"
E3. BusinessProcess "Create order" (inside E2)
E4. BusinessProcess "Verify total exposure to customer" (inside E2)
E5. BusinessProcess "Accept order" (inside E2)
E6. BusinessProcess "Inform customer" (inside E2)
E7. BusinessEvent "Customer order"
E8. ApplicationService "Customer order administration service"
E9. ApplicationService "Customer order history information service"
E10. ApplicationComponent "Order management application"
E11. ApplicationService "Shipping order creation service"
E12. ApplicationService "Customer information service"
E13. ApplicationComponent "EAI bus"
E14. ApplicationComponent "Shipping application"
E15. ApplicationComponent "Customer data management application"

Relationships:
R1. Realization from E2 to E1
R2. Triggering from E3 to E4
R3. Triggering from E4 to E5
R4. Triggering from E5 to E6
R5. Triggering from E7 to E2
R6. Flow from E15 to E13
R7. Realization from E10 to E8
R8. Realization from E10 to E9
R9. Serving from E8 to E6
R10. Serving from E8 to E5
R11. Serving from E12 to E10
R12. Serving from E9 to E4
R13. Flow from E14 to E13
R14. Serving from E11 to E10
R15. Realization from E13 to E11
R16. Flow from E13 to E15
R17. Flow from E13 to E14
R18. Realization from E13 to E12
