Draw the following UML diagram in UML XMI. It has 18 elements and 8 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Join002_Test$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "wait" (inside E2)
E5. State "S1" (inside E2)
E6. Region "Region1" (inside E5)
E7. State "S1.1" (inside E6)
E8. Region "Region1" (inside E7)
E9. Pseudostate with kind=initial "Initial1" (inside E8)
E10. State "S1.2.1" (inside E8)
E11. Region "Region2" (inside E7)
E12. Pseudostate with kind=initial "Initial1" (inside E11)
E13. State "S1.1.1" (inside E11)
E14. Pseudostate with kind=join "Join1" (inside E6)
E15. Activity "exit" (inside E5)
E16. FinalState "FinalState1" (inside E2)
E17. State "S2" (inside E2)
E18. Activity "entry" (inside E17)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E7 "T2"
R3. Transition from E12 to E13 "T1.1"
R4. Transition from E9 to E10 "T2.1"
R5. Transition from E13 to E14 "T1.2"
R6. Transition from E10 to E14 "T2.2"
R7. Transition from E14 to E17 "T3"
R8. Transition from E17 to E16 "T4"
