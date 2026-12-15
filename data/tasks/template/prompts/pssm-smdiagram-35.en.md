Draw the following UML diagram in UML XMI. It has 8 elements and 2 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Terminate003_Test$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "wait" (inside E2)
E5. State "S1" (inside E2)
E6. Region "Region1" (inside E5)
E7. Pseudostate with kind=terminate "Terminate1" (inside E6)
E8. Activity "testEnd" (inside E5)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E7 "T2"
