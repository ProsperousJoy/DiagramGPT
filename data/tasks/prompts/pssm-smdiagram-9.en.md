Draw the following UML diagram in UML XMI. It has 12 elements and 4 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Entering004_Test$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "S1" (inside E2)
E5. Region "Region1" (inside E4)
E6. State "S1.1" (inside E5)
E7. Activity "entry" (inside E6)
E8. FinalState "FinalState1" (inside E5)
E9. Activity "entry" (inside E4)
E10. Activity "exit" (inside E4)
E11. FinalState "FinalState1" (inside E2)
E12. State "waiting" (inside E2)

Relationships:
R1. Transition from E3 to E12 "T1"
R2. Transition from E6 to E8 "T1.1"
R3. Transition from E4 to E11 "T3"
R4. Transition from E12 to E4 "T2"
