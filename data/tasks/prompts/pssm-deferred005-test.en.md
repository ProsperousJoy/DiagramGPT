Draw the following UML diagram in UML XMI. It has 9 elements and 6 relationships.
Title: Deferred005_Test

Elements:
E1. StateMachine "Deferred005_Test$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "wait" (inside E2)
E5. State "S1" (inside E2)
E6. Activity "exit" (inside E5)
E7. State "S2" (inside E2)
E8. Activity "entry" (inside E7)
E9. FinalState "FinalState1" (inside E2)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E5 "T2"
R3. Transition from E5 to E7 "T3"
R4. Transition from E7 to E7 "T5"
R5. Transition from E7 to E7 "T4"
R6. Transition from E7 to E9 "T6"
