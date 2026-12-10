Draw the following UML diagram in UML XMI. It has 9 elements and 3 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Transition010$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "Waiting" (inside E2)
E5. Activity "exit" (inside E4)
E6. State "S1" (inside E2)
E7. Activity "entry" (inside E6)
E8. Activity "exit" (inside E6)
E9. FinalState "FinalState1" (inside E2)

Relationships:
R1. Transition from E3 to E4
R2. Transition from E4 to E6 "T1"
R3. Transition from E6 to E9 "T2"
