Draw the following UML diagram in UML XMI. It has 15 elements and 7 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Join001_Test$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "wait" (inside E2)
E5. State "S1" (inside E2)
E6. Region "Region1" (inside E5)
E7. State "S2.1" (inside E6)
E8. Activity "exit" (inside E7)
E9. Region "Region2" (inside E5)
E10. State "S1.1" (inside E9)
E11. Activity "exit" (inside E10)
E12. Activity "exit" (inside E5)
E13. Pseudostate with kind=fork "Fork1" (inside E2)
E14. Pseudostate with kind=join "Join1" (inside E2)
E15. FinalState "FinalState1" (inside E2)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E13 "T2"
R3. Transition from E13 to E10 "T2.1"
R4. Transition from E13 to E7 "T2.2"
R5. Transition from E10 to E14 "T2.3"
R6. Transition from E7 to E14 "T2.4"
R7. Transition from E14 to E15 "T3"
