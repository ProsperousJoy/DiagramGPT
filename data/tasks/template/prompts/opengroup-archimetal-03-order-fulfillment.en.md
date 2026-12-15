Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 10 relationships.
Title: 03. Order fulfillment

Elements:
E1. BusinessRole "Production planner"
E2. BusinessRole "Logistics planner"
E3. BusinessRole "Manufacturing engineer"
E4. BusinessEvent "Contract in place"
E5. BusinessProcess "Activate plan"
E6. BusinessProcess "Activate delivery schedule"
E7. BusinessProcess "Ready production line"
E8. BusinessProcess "Produce order"
E9. BusinessProcess "Send delivery orders"
E10. ApplicationService "ERP"

Relationships:
R1. Triggering from E4 to E5
R2. Triggering from E5 to E6
R3. Triggering from E6 to E7
R4. Composition from E6 to E9
R5. Triggering from E7 to E8
R6. Assignment from E1 to E5
R7. Assignment from E2 to E6
R8. Assignment from E3 to E7
R9. Serving from E10 to E5
R10. Serving from E10 to E6
