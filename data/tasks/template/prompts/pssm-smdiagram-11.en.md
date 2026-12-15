Draw the following UML diagram in UML XMI. It has 10 elements and 6 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Event015_Test$behavior$1"
E2. Region "Region2" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "waiting" (inside E2)
E5. State "S1" (inside E2)
E6. Region "Region1" (inside E5)
E7. Pseudostate with kind=initial "Initial1" (inside E6)
E8. State "S1.1" (inside E6)
E9. FinalState "FS1.2" (inside E6)
E10. FinalState "FSR1" (inside E2)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E5 "T2"
R3. Transition from E7 to E8 "T1.1"
R4. Transition from E8 to E9 "T1.2"
R5. Transition from E8 to E9 "T1.3"
R6. Transition from E5 to E10 "T3"
