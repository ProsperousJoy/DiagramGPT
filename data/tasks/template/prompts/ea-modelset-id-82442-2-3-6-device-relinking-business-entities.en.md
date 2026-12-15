Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 13 relationships.
Title: 2.3.6. Device relinking - Business Entities

Elements:
E1. BusinessObject "User"
E2. BusinessProcess "Device relinking"
E3. BusinessProcess "Device enrollment" (inside E2)
E4. BusinessEvent "Ready for donations"
E5. BusinessProcess "Device information submission" (inside E2)
E6. BusinessEvent "Device information changed" (inside E2)
E7. BusinessEvent "Device relinking option accepted"
E8. AndJunction "AND" (inside E2)
E9. BusinessProcess "Device registration" (inside E2)
E10. BusinessEvent "Device changed" (inside E2)
E11. OrJunction "OR"
E12. BusinessEvent "Ready for interactions"
E13. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Main business entities and the access relations with the process components affecting them"

Relationships:
R1. Flow from E3 to E9 "redirect to mobile"
R2. Access with accessType=ReadWrite from E3 to E1 "R/W"
R3. Triggering from E9 to E10
R4. Access with accessType=ReadWrite from E9 to E1 "R/W"
R5. Triggering from E5 to E6
R6. Access with accessType=ReadWrite from E5 to E1 "R/W"
R7. Flow from E8 to E9
R8. Flow from E8 to E3
R9. Triggering from E10 to E11
R10. Flow from E6 to E8
R11. Flow from E7 to E5
R12. Triggering from E11 to E4
R13. Triggering from E11 to E12
