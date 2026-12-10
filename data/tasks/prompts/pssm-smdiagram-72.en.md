Draw the following UML diagram in UML XMI. It has 14 elements and 5 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Event017_Test_B$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "wait" (inside E2)
E5. State "S1" (inside E2)
E6. Region "Region1" (inside E5)
E7. Pseudostate with kind=initial "Initial1" (inside E6)
E8. State "S1" (inside E6)
E9. Activity "entry" (inside E8)
E10. Activity "exit" (inside E8)
E11. Activity "doActivity" (inside E8)
E12. FinalState "FinalState1" (inside E6)
E13. Activity "entry" (inside E5)
E14. FinalState "FinalState1" (inside E2)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E5 "T2"
R3. Transition from E5 to E14 "T3"
R4. Transition from E7 to E8 "T1.1"
R5. Transition from E8 to E12 "T1.2"
