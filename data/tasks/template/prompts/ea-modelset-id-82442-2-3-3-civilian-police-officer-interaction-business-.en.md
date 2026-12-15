Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 32 relationships.
Title: 2.3.3. Civilian / Police Officer interaction - Business Entities

Elements:
E1. BusinessObject "Track"
E2. BusinessObject "User"
E3. BusinessObject "Interaction"
E4. BusinessObject "Score"
E5. BusinessProcess "Interaction"
E6. BusinessProcess "Virtual interaction" (inside E5)
E7. BusinessProcess "Points assignment" (inside E5)
E8. BusinessEvent "Points balance updated"
E9. BusinessEvent "Interaction accepted" (inside E5)
E10. BusinessProcess "Civilian / Police Officer virtual handshake" (inside E5)
E11. OrJunction "OR" (inside E5)
E12. BusinessEvent "Ready for interactions"
E13. BusinessProcess "Interaction analysis & detection" (inside E5)
E14. BusinessEvent "Possible interaction detected" (inside E5)
E15. BusinessProcess "Interaction acceptance (both parties)" (inside E5)
E16. BusinessProcess "Physical interaction" (inside E5)
E17. BusinessEvent "Interaction confirmed" (inside E5)
E18. OrJunction "OR" (inside E5)
E19. OrJunction "OR" (inside E5)
E20. BusinessEvent "Interaction ignored (explicit or timeout)" (inside E5)
E21. BusinessProcess "Post on HeyBlue social media" (inside E5)
E22. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Main business entities and the access relations with the process components affecting them"

Relationships:
R1. Flow from E12 to E13
R2. Triggering from E6 to E17
R3. Access with accessType=Read from E6 to E2 "R"
R4. Access with accessType=ReadWrite from E6 to E3
R5. Flow from E19 to E21 "optional"
R6. Flow from E19 to E7
R7. Triggering from E7 to E8
R8. Access with accessType=ReadWrite from E7 to E4 "R/W"
R9. Access with accessType=ReadWrite from E7 to E3 "R/W"
R10. Flow from E18 to E20
R11. Flow from E18 to E9
R12. Triggering from E13 to E14
R13. Access with accessType=Read from E13 to E1 "R"
R14. Access with accessType=Read from E13 to E2 "R"
R15. Access with accessType=Write from E13 to E3 "W"
R16. Flow from E11 to E16 "optional"
R17. Flow from E11 to E6
R18. Flow from E15 to E18
R19. Access with accessType=ReadWrite from E15 to E3 "R/W"
R20. Access with accessType=Read from E15 to E2 "R"
R21. Flow from E9 to E10
R22. Flow from E17 to E19
R23. Triggering from E16 to E17
R24. Access with accessType=Read from E16 to E2 "R"
R25. Access with accessType=ReadWrite from E16 to E3 "R/W"
R26. Flow from E21 to E7
R27. Access with accessType=ReadWrite from E21 to E3 "R/W"
R28. Flow from E20 to E13 "state not changed"
R29. Flow from E10 to E11
R30. Access with accessType=Read from E10 to E2 "R"
R31. Access with accessType=Write from E10 to E3 "W"
R32. Flow from E14 to E15
