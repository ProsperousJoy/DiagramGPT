Draw the following UML diagram in UML XMI. It has 13 elements and 5 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Event002$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "Waiting" (inside E2)
E5. State "S1" (inside E2)
E6. Region "Region1" (inside E5)
E7. Pseudostate with kind=initial "Initial1" (inside E6)
E8. State "S1.1" (inside E6)
E9. Activity "entry" (inside E8)
E10. State "S2.2" (inside E6)
E11. Activity "entry" (inside E5)
E12. Activity "exit" (inside E5)
E13. FinalState "FinalState1" (inside E2)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E5 "T2"
R3. Transition from E7 to E8 "T1.1"
R4. Transition from E8 to E10 "T1.2"
R5. Transition from E5 to E13 "T3"
