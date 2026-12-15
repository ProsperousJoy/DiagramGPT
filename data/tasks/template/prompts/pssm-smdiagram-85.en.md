Draw the following UML diagram in UML XMI. It has 18 elements and 8 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "History001_Test_D$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "wait" (inside E2)
E5. Pseudostate with kind=deepHistory "DeepHistory1" (inside E2)
E6. State "S1" (inside E2)
E7. Region "Region1" (inside E6)
E8. Pseudostate with kind=initial "Initial1" (inside E7)
E9. State "S1.1" (inside E7)
E10. Activity "entry" (inside E9)
E11. State "S1.2" (inside E7)
E12. Activity "entry" (inside E11)
E13. FinalState "FinalState1" (inside E7)
E14. Activity "entry" (inside E6)
E15. Activity "exit" (inside E6)
E16. State "S2" (inside E2)
E17. Activity "entry" (inside E16)
E18. FinalState "FinalState1" (inside E2)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E6 "T2"
R3. Transition from E11 to E5 "T3"
R4. Transition from E6 to E16 "T4"
R5. Transition from E16 to E18 "T5"
R6. Transition from E8 to E9 "T1.1"
R7. Transition from E9 to E11 "T1.2"
R8. Transition from E11 to E13 "T1.3"
