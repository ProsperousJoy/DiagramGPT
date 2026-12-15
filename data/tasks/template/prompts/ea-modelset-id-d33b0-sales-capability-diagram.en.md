Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 15 relationships.
Title: Sales Capability Diagram

Elements:
E1. Capability "Sales"
E2. Capability "Direct Sales Channel & Shopping"
E3. Capability "Reservation Ticketing"
E4. Capability "Sales Channel Management"
E5. Capability "Sales Agent Channels"
E6. Capability "Inventory Management"
E7. BusinessProcess "Sales Process"
E8. BusinessProcess "Define Sales Channel Strategy" (inside E7)
E9. BusinessProcess "Inventory Management" (inside E7)
E10. BusinessProcess "Sales Channel Management" (inside E7)
E11. BusinessProcess "Sales" (inside E7)
E12. BusinessProcess "Reservation of Tickets" (inside E7)

Relationships:
R1. Realization from E7 to E1
R2. Triggering from E8 to E9
R3. Realization from E8 to E5
R4. Triggering from E9 to E10
R5. Realization from E9 to E6
R6. Triggering from E10 to E11
R7. Realization from E10 to E4
R8. Triggering from E11 to E12
R9. Realization from E11 to E2
R10. Realization from E12 to E3
R11. Composition from E1 to E3
R12. Composition from E1 to E6
R13. Composition from E1 to E2
R14. Composition from E1 to E4
R15. Composition from E1 to E5
