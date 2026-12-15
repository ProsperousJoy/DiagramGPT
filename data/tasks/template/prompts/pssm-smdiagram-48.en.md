Draw the following UML diagram in UML XMI. It has 18 elements and 8 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Deferred003_Test$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "wait" (inside E2)
E5. State "S1" (inside E2)
E6. Region "Region1" (inside E5)
E7. State "S1.1" (inside E6)
E8. Region "Region1" (inside E7)
E9. State "S1.1.1" (inside E8)
E10. Activity "exit" (inside E9)
E11. Pseudostate with kind=initial "Initial1" (inside E8)
E12. FinalState "FinalState1" (inside E8)
E13. Activity "exit" (inside E7)
E14. Pseudostate with kind=initial "Initial1" (inside E6)
E15. State "S1.2" (inside E6)
E16. Activity "exit" (inside E15)
E17. FinalState "FinalState1" (inside E6)
E18. FinalState "FinalState1" (inside E2)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E5 "T2"
R3. Transition from E14 to E7 "T1.1"
R4. Transition from E11 to E9 "T1.1.1"
R5. Transition from E9 to E12 "T1.1.2"
R6. Transition from E5 to E18 "T3"
R7. Transition from E7 to E15 "T1.2"
R8. Transition from E15 to E17 "T1.3"
