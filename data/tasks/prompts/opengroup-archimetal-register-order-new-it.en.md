Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 16 relationships.
Title: Register order_new_IT

Elements:
E1. BusinessActor "DC Benelux"
E2. BusinessService "Order registration service"
E3. BusinessProcess "Register order"
E4. BusinessProcess "Create order" (inside E3)
E5. BusinessProcess "Verify total exposure to customer" (inside E3)
E6. BusinessProcess "Accept order" (inside E3)
E7. BusinessEvent "Customer order"
E8. ApplicationService "Verify customer exposure service"
E9. ApplicationService "Order administration service"
E10. BusinessEvent "Customer order update"
E11. BusinessProcess "Track customer order"
E12. ApplicationComponent "CRM system"
E13. ApplicationService "Total customer debt information service"
E14. ApplicationComponent "Financial application"
E15. ApplicationCollaboration "Total customer debt"
E16. ApplicationComponent "EAI bus"

Relationships:
R1. Realization from E3 to E2
R2. Triggering from E5 to E6
R3. Triggering from E4 to E5
R4. Triggering from E6 to E10
R5. Triggering from E7 to E3
R6. Triggering from E10 to E11
R7. Serving from E13 to E12
R8. Serving from E8 to E5
R9. Serving from E9 to E4
R10. Serving from E9 to E6
R11. Realization from E12 to E8
R12. Realization from E12 to E9
R13. Assignment from E1 to E3
R14. Aggregation from E15 to E14
R15. Aggregation from E15 to E16
R16. Realization from E15 to E13
