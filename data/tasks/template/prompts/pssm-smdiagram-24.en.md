Draw the following UML diagram in UML XMI. It has 9 elements and 5 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Behavior003_Test_A$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "wait" (inside E2)
E5. State "S1" (inside E2)
E6. Activity "doActivity" (inside E5)
E7. Activity "entry" (inside E5)
E8. FinalState "FS1" (inside E2)
E9. State "error" (inside E2)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E5 "T2"
R3. Transition from E9 to E8 "T4"
R4. Transition from E5 to E9 "T3"
R5. Transition from E5 to E8 "T5"
