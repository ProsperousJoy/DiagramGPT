Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 18 relationships.
Title: Transmit orders_IT_all

Elements:
E1. BusinessProcess "Transmit orders"
E2. BusinessProcess "Create bulk order" (inside E1)
E3. BusinessEvent "Day end"
E4. BusinessProcess "Transmit to production" (inside E1)
E5. BusinessRole "DC Benelux"
E6. ApplicationService "Bulk order creation service"
E7. ApplicationService "Bulk order transmission service"
E8. ApplicationComponent "Order management application"
E9. ApplicationComponent "EAI bus"
E10. ApplicationComponent "DC order management"
E11. ApplicationService "DC orders statuses service"
E12. ApplicationService "DC orders registration service"
E13. BusinessProcess "Process DC order"
E14. BusinessProcess "Register DC order" (inside E13)
E15. BusinessProcess "Check availability" (inside E13)
E16. BusinessProcess "Create production order" (inside E13)
E17. BusinessProcess "Create shipping order" (inside E13)
E18. BusinessProcess "Update DC order" (inside E13)
E19. BusinessProcess "Inform DCs" (inside E13)
E20. BusinessRole "PC"

Relationships:
R1. Serving from E6 to E2
R2. Triggering from E14 to E15
R3. Triggering from E16 to E17
R4. Triggering from E17 to E18
R5. Triggering from E18 to E19
R6. Serving from E12 to E14
R7. Serving from E11 to E19
R8. Realization from E10 to E11
R9. Flow from E10 to E9
R10. Realization from E10 to E12
R11. Triggering from E3 to E1
R12. Flow from E9 to E8
R13. Flow from E9 to E10
R14. Triggering from E2 to E4
R15. Serving from E7 to E4
R16. Realization from E8 to E6
R17. Flow from E8 to E9
R18. Realization from E8 to E7
