Draw the following UML diagram in UML XMI. It has 10 elements and 3 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Redefinition002_Test_Redefinition_Second$behavior$1"
E2. Region "Region1" (inside E1)
E3. State "wait'" (inside E2)
E4. State "S1''" (inside E2)
E5. Region "Region1" (inside E4)
E6. State "S1.1'" (inside E5)
E7. Activity "entry" (inside E6)
E8. State "S1.2" (inside E5)
E9. Activity "exit" (inside E8)
E10. FinalState "FinalState1" (inside E5)

Relationships:
R1. Transition from E3 to E4 "T2"
R2. Transition from E6 to E8 "T1.2"
R3. Transition from E8 to E10 "T1.3"
