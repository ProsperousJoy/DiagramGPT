Draw the following UML diagram in UML XMI. It has 7 elements and 6 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Choice003_Test$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. Pseudostate with kind=choice "Choice1" (inside E2)
E5. State "wait" (inside E2)
E6. FinalState "FS1" (inside E2)
E7. State "S1" (inside E2)

Relationships:
R1. Transition from E3 to E5 "T1"
R2. Transition from E5 to E4 "T2"
R3. Transition from E4 to E7 "T4"
R4. Transition from E4 to E7 "T3"
R5. Transition from E4 to E7 "T5"
R6. Transition from E7 to E6 "T6"
