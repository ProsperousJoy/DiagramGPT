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
R1. Triggering from E2 to E4
R2. Serving from E7 to E4
R3. Realization from E8 to E6
R4. Realization from E8 to E7
R5. Flow from E8 to E9
R6. Serving from E6 to E2
R7. Triggering from E14 to E15
R8. Triggering from E16 to E17
R9. Triggering from E17 to E18
R10. Triggering from E18 to E19
R11. Serving from E12 to E14
R12. Serving from E11 to E19
R13. Realization from E10 to E12
R14. Realization from E10 to E11
R15. Flow from E10 to E9
R16. Triggering from E3 to E1
R17. Flow from E9 to E10
R18. Flow from E9 to E8
