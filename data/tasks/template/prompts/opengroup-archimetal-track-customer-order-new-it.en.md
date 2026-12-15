Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 10 relationships.
Title: Track customer order_new_IT

Elements:
E1. BusinessService "Order information service"
E2. BusinessProcess "Track customer order"
E3. BusinessProcess "Send notification to customer" (inside E2)
E4. BusinessProcess "Prepare notification message" (inside E2)
E5. BusinessActor "HQ"
E6. BusinessEvent "Customer order update"
E7. ApplicationService "Customer order tracking service"
E8. ApplicationComponent "Customer order monitoring application"
E9. ApplicationService "Customer information service"
E10. ApplicationComponent "CRM system"
E11. ApplicationCollaboration "Customer order status"
E12. ApplicationComponent "EAI bus"

Relationships:
R1. Realization from E2 to E1
R2. Triggering from E4 to E3
R3. Serving from E7 to E2
R4. Triggering from E6 to E2
R5. Realization from E8 to E7
R6. Serving from E9 to E8
R7. Assignment from E5 to E2
R8. Aggregation from E11 to E10
R9. Aggregation from E11 to E12
R10. Realization from E11 to E9
