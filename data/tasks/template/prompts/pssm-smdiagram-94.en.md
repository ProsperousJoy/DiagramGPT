Draw the following UML diagram in UML XMI. It has 11 elements and 5 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Redefinition004_Test_Prime$behavior$1"
E2. Region "Region1" (inside E1)
E3. State "S1'" (inside E2)
E4. Region "Region1" (inside E3)
E5. State "S1.1'" (inside E4)
E6. Activity "entry" (inside E5)
E7. State "S1.2'" (inside E4)
E8. Activity "entry" (inside E7)
E9. FinalState "FinalState1" (inside E4)
E10. State "wait'" (inside E2)
E11. FinalState "FinalState1" (inside E2)

Relationships:
R1. Transition from E10 to E3 "T2'"
R2. Transition from E5 to E7 "T1.2'"
R3. Transition from E3 to E11 "T3"
R4. Transition from E7 to E5 "1.3"
R5. Transition from E7 to E9 "T1.4"
