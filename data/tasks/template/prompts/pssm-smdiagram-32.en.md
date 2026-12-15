Draw the following UML diagram in UML XMI. It has 18 elements and 8 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Fork002_Test$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "wait" (inside E2)
E5. State "S1" (inside E2)
E6. Region "Region1" (inside E5)
E7. Pseudostate with kind=fork "Fork1" (inside E6)
E8. State "S1.1" (inside E6)
E9. Region "Region1" (inside E8)
E10. State "S1.1.1" (inside E9)
E11. FinalState "FinalState1" (inside E9)
E12. Region "Region2" (inside E8)
E13. State "S1.2.1" (inside E12)
E14. FinalState "FinalState1" (inside E12)
E15. Activity "entry" (inside E8)
E16. FinalState "FinalState1" (inside E6)
E17. Activity "entry" (inside E5)
E18. FinalState "FinalState1" (inside E2)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E7 "T2"
R3. Transition from E7 to E10 "T2.1"
R4. Transition from E7 to E13 "T2.2"
R5. Transition from E13 to E14 "T2.4"
R6. Transition from E10 to E11 "T2.3"
R7. Transition from E8 to E16 "T2.5"
R8. Transition from E5 to E18 "T3"
