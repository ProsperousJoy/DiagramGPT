Draw the following UML diagram in UML XMI. It has 7 elements and 2 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "doActivity"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "S1-DoActivity" (inside E2)
E5. Activity "entry" (inside E4)
E6. Activity "exit" (inside E4)
E7. FinalState "FinalState1" (inside E2)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E7 "T2"
