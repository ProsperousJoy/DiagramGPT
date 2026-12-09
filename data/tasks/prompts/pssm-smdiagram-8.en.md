Draw the following UML diagram in UML XMI. It has 17 elements and 7 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Exit001_Test$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "S1" (inside E2)
E5. Region "Region1" (inside E4)
E6. State "S1.1" (inside E5)
E7. Region "Region1" (inside E6)
E8. Pseudostate with kind=initial "Initial1" (inside E7)
E9. State "S1.1.1" (inside E7)
E10. Activity "exit" (inside E9)
E11. Activity "exit" (inside E6)
E12. Pseudostate with kind=initial "Initial1" (inside E5)
E13. Activity "exit" (inside E4)
E14. Pseudostate with kind=exitPoint "ExitPoint1" (inside E4)
E15. State "S2" (inside E2)
E16. FinalState "FinalState1" (inside E2)
E17. State "wait" (inside E2)

Relationships:
R1. Transition from E3 to E17 "T1"
R2. Transition from E12 to E6 "T1.1"
R3. Transition from E8 to E9 "T1.1.1"
R4. Transition from E9 to E14 "T1.2"
R5. Transition from E15 to E16 "T4"
R6. Transition from E14 to E15 "T3"
R7. Transition from E17 to E4 "T2"
