Draw the following UML diagram in UML XMI. It has 19 elements and 6 relationships.
Title: SM_Exiting_001_Test

Elements:
E1. StateMachine "Exiting001_Test$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "waiting" (inside E2)
E5. State "S1" (inside E2)
E6. Region "Region1" (inside E5)
E7. Pseudostate with kind=initial "Initial1" (inside E6)
E8. State "S1.1" (inside E6)
E9. Region "Region1" (inside E8)
E10. Pseudostate with kind=initial "Initial1" (inside E9)
E11. State "S1.1.1" (inside E9)
E12. Activity "exit" (inside E11)
E13. Activity "exit" (inside E8)
E14. Region "Region2" (inside E5)
E15. Pseudostate with kind=initial "Initial1" (inside E14)
E16. State "S2.1" (inside E14)
E17. Activity "exit" (inside E16)
E18. Activity "exit" (inside E5)
E19. FinalState "FS1" (inside E2)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E5 "T2"
R3. Transition from E5 to E19 "T3"
R4. Transition from E7 to E8 "T1.1"
R5. Transition from E10 to E11 "T1.1.1"
R6. Transition from E15 to E16
