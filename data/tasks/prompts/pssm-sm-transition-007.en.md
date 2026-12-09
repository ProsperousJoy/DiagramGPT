Draw the following UML diagram in UML XMI. It has 7 elements and 5 relationships.
Title: SM_Transition_007

Elements:
E1. StateMachine "Transition007_Test$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "S1" (inside E2)
E5. State "S3" (inside E2)
E6. FinalState "FinalState1" (inside E2)
E7. State "S2" (inside E2)

Relationships:
R1. Transition from E3 to E4 "Initial_S1"
R2. Transition from E4 to E5 "T1"
R3. Transition from E4 to E7 "T3"
R4. Transition from E7 to E6 "T4"
R5. Transition from E5 to E4 "T2"
