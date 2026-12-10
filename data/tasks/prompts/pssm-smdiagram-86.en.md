Draw the following UML diagram in UML XMI. It has 17 elements and 7 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "History002_Test_D$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "wait" (inside E2)
E5. State "S1" (inside E2)
E6. Region "Region1" (inside E5)
E7. Pseudostate with kind=shallowHistory "ShallowHistory1" (inside E6)
E8. Pseudostate with kind=initial "Initial1" (inside E6)
E9. State "S1.1" (inside E6)
E10. Activity "entry" (inside E9)
E11. Activity "exit" (inside E9)
E12. FinalState "FinalState1" (inside E6)
E13. State "S1.2" (inside E6)
E14. Activity "entry" (inside E13)
E15. Activity "entry" (inside E5)
E16. Activity "exit" (inside E5)
E17. FinalState "FinalState1" (inside E2)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E5 "T2"
R3. Transition from E5 to E7 "T3"
R4. Transition from E8 to E9 "T1.1"
R5. Transition from E9 to E12 "T1.2"
R6. Transition from E7 to E13 "T1.3"
R7. Transition from E13 to E17 "T1.4"
