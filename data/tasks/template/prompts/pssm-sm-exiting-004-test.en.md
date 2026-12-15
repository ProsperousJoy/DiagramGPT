Draw the following UML diagram in UML XMI. It has 12 elements and 5 relationships.
Title: SM_Exiting_004_Test

Elements:
E1. StateMachine "Exiting004$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "S1" (inside E2)
E5. Region "Region1" (inside E4)
E6. Pseudostate with kind=initial "Initial1" (inside E5)
E7. State "S1.1" (inside E5)
E8. Activity "exit" (inside E7)
E9. Pseudostate with kind=exitPoint "ExitPoint1" (inside E4)
E10. Activity "exit" (inside E4)
E11. FinalState "FS1" (inside E2)
E12. State "waiting" (inside E2)

Relationships:
R1. Transition from E3 to E12 "T1"
R2. Transition from E6 to E7 "T1.1"
R3. Transition from E7 to E9 "T1.2"
R4. Transition from E9 to E11 "T3"
R5. Transition from E12 to E4 "T2"
