Draw the following UML diagram in UML XMI. It has 6 elements and 4 relationships.
Title: SM_Transition_022

Elements:
E1. StateMachine "Transition022_Test$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "Incrementing" (inside E2)
E5. FinalState "FS1" (inside E2)
E6. State "Waiting" (inside E2)

Relationships:
R1. Transition from E3 to E6 "T1"
R2. Transition from E4 to E5 "T4"
R3. Transition from E4 to E4 "T3"
R4. Transition from E6 to E4 "T2"
