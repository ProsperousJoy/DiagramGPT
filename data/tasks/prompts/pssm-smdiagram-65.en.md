Draw the following UML diagram in UML XMI. It has 8 elements and 2 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Redefinition002_Test_Redefinition_Prime$behavior$1"
E2. Region "Region1" (inside E1)
E3. State "S1'" (inside E2)
E4. Region "Region1" (inside E3)
E5. Pseudostate with kind=initial "Initial1" (inside E4)
E6. State "S1.1" (inside E4)
E7. Activity "entry" (inside E3)
E8. FinalState "FinalState1" (inside E2)

Relationships:
R1. Transition from E3 to E8 "T3"
R2. Transition from E5 to E6 "T1.1"
