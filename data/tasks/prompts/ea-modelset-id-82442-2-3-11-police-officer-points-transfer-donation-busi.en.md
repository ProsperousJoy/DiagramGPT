Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 18 elements and 23 relationships.
Title: 2.3.11. Police Officer points transfer / donation - Business Entities

Elements:
E1. BusinessObject "Content"
E2. BusinessObject "User"
E3. BusinessObject "Score"
E4. BusinessProcess "Police Officer points transfer / donation"
E5. BusinessEvent "Transfer decided" (inside E4)
E6. BusinessProcess "Receiver Police Officer selection" (inside E4)
E7. BusinessProcess "Points transfer" (inside E4)
E8. BusinessEvent "Ready for interactions"
E9. BusinessEvent "Donation decided" (inside E4)
E10. BusinessEvent "Points balance updated" (inside E4)
E11. BusinessProcess "Charity selection" (inside E4)
E12. BusinessProcess "Points donation" (inside E4)
E13. BusinessProcess "Charity Storefront interaction" (inside E4)
E14. BusinessEvent "Transfer/Donation delayed" (inside E4)
E15. OrJunction "OR" (inside E4)
E16. OrJunction "OR" (inside E4)
E17. BusinessProcess "Family in need selection" (inside E4)
E18. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Main business entities and the access relations with the process components affecting them"

Relationships:
R1. Flow from E6 to E7
R2. Access with accessType=Read from E6 to E2 "R"
R3. Triggering from E7 to E10
R4. Access with accessType=ReadWrite from E7 to E3 "R/W"
R5. Triggering from E12 to E10
R6. Access with accessType=ReadWrite from E12 to E3 "R/W"
R7. Flow from E11 to E12
R8. Access with accessType=Read from E11 to E2 "R"
R9. Flow from E9 to E11
R10. Flow from E14 to E10 "state not changed"
R11. Triggering from E10 to E8
R12. Flow from E13 to E16
R13. Access with accessType=Read from E13 to E2 "R"
R14. Access with accessType=Read from E13 to E1 "R"
R15. Flow from E16 to E14
R16. Flow from E16 to E9
R17. Flow from E15 to E13
R18. Flow from E15 to E5
R19. Flow from E15 to E17
R20. Flow from E5 to E6
R21. Flow from E17 to E12
R22. Access with accessType=Read from E17 to E2 "R"
R23. Flow from E10 to E15
