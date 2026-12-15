Draw the following UML diagram in UML XMI. It has 15 elements and 7 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Transition011_Test_A$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "wait" (inside E2)
E5. State "S1" (inside E2)
E6. Region "Region1" (inside E5)
E7. State "S1.1" (inside E6)
E8. Activity "entry" (inside E7)
E9. Activity "exit" (inside E7)
E10. Pseudostate with kind=initial "Initial1" (inside E6)
E11. State "S1.2" (inside E6)
E12. Activity "entry" (inside E11)
E13. FinalState "FinalState1" (inside E6)
E14. Activity "exit" (inside E5)
E15. FinalState "FinalState1" (inside E2)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E5 "T2"
R3. Transition from E10 to E7 "T1.1"
R4. Transition from E5 to E15 "T3"
R5. Transition from E7 to E11 "T1.2"
R6. Transition from E5 to E11 "T1.3"
R7. Transition from E11 to E13 "T1.4"
