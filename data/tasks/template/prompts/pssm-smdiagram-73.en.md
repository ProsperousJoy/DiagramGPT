Draw the following UML diagram in UML XMI. It has 20 elements and 9 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "History001_Test_A$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "wait" (inside E2)
E5. State "S1" (inside E2)
E6. Region "Region1" (inside E5)
E7. Pseudostate with kind=initial "Initial1" (inside E6)
E8. State "S1.1" (inside E6)
E9. Region "Region1" (inside E8)
E10. Pseudostate with kind=initial "Initial1" (inside E9)
E11. State "S1.1.1" (inside E9)
E12. Activity "entry" (inside E11)
E13. State "S1.1.2" (inside E9)
E14. Activity "entry" (inside E13)
E15. FinalState "FinalState1" (inside E9)
E16. Activity "entry" (inside E8)
E17. Pseudostate with kind=deepHistory "DeepHistory1" (inside E6)
E18. FinalState "FinalState1" (inside E6)
E19. Activity "entry" (inside E5)
E20. FinalState "FinalState1" (inside E2)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E5 "T2"
R3. Transition from E7 to E8 "T1.1"
R4. Transition from E10 to E11 "T1.1.1"
R5. Transition from E11 to E13 "T1.1.2"
R6. Transition from E13 to E15 "T1.1.3"
R7. Transition from E5 to E17 "T3"
R8. Transition from E8 to E18 "T1.2"
R9. Transition from E5 to E20 "T4"
