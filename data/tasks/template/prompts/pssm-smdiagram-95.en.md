Draw the following UML diagram in UML XMI. It has 12 elements and 3 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Redefinition005_Test$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "wait" (inside E2)
E5. State "S1" (inside E2)
E6. Activity "entry" (inside E5)
E7. Activity "exit" (inside E5)
E8. Activity "doActivity" (inside E5)
E9. State "S2" (inside E2)
E10. Activity "entry" (inside E9)
E11. Activity "exit" (inside E9)
E12. Activity "doActivity" (inside E9)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E5 "T2"
R3. Transition from E5 to E9 "T3"
