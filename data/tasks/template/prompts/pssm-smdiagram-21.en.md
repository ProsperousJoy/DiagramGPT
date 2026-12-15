Draw the following UML diagram in UML XMI. It has 8 elements and 5 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Choice001_Test$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "Increment" (inside E2)
E5. Activity "increment" (inside E4)
E6. State "wait" (inside E2)
E7. Pseudostate with kind=choice "Choice1" (inside E2)
E8. FinalState "FS1" (inside E2)

Relationships:
R1. Transition from E3 to E6 "T1"
R2. Transition from E6 to E4 "T2"
R3. Transition from E4 to E7 "T3"
R4. Transition from E7 to E8 "T5"
R5. Transition from E7 to E4 "T4"
