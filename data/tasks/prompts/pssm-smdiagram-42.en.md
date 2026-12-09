Draw the following UML diagram in UML XMI. It has 9 elements and 4 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Exiting002_Test$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "wait" (inside E2)
E5. State "S1" (inside E2)
E6. Activity "doActivity" (inside E5)
E7. Activity "exit" (inside E5)
E8. FinalState "FinalState1" (inside E2)
E9. State "end" (inside E2)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E5 "T2"
R3. Transition from E9 to E8 "T4"
R4. Transition from E5 to E9 "T3"
