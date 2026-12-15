Draw the following UML diagram in UML XMI. It has 7 elements and 4 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Deferred006_Test_B$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "S2" (inside E2)
E5. Activity "doActivity" (inside E4)
E6. FinalState "FinalState1" (inside E2)
E7. State "S1" (inside E2)

Relationships:
R1. Transition from E3 to E7 "T1"
R2. Transition from E4 to E6 "T3"
R3. Transition from E4 to E6 "T4"
R4. Transition from E7 to E4 "T2"
