Draw the following UML diagram in UML XMI. It has 8 elements and 6 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Choice004_Test$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "wait" (inside E2)
E5. State "S1" (inside E2)
E6. Pseudostate with kind=choice "Choice1" (inside E2)
E7. FinalState "FinalState1" (inside E2)
E8. State "S2" (inside E2)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E5 "T2"
R3. Transition from E5 to E6 "T3"
R4. Transition from E6 to E8 "T5"
R5. Transition from E6 to E8 "T4"
R6. Transition from E8 to E7 "T6"
