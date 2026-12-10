Draw the following UML diagram in UML XMI. It has 23 elements and 11 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "History001_Test_B$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "wait" (inside E2)
E5. State "S1" (inside E2)
E6. Region "Region1" (inside E5)
E7. Pseudostate with kind=deepHistory "DeepHistory1" (inside E6)
E8. Pseudostate with kind=initial "Initial1" (inside E6)
E9. State "S1.1" (inside E6)
E10. Activity "entry" (inside E9)
E11. State "S1.2" (inside E6)
E12. Region "Region1" (inside E11)
E13. Pseudostate with kind=initial "Initial1" (inside E12)
E14. State "S1.2.1" (inside E12)
E15. Activity "entry" (inside E14)
E16. State "S1.2.2" (inside E12)
E17. Activity "entry" (inside E16)
E18. FinalState "FinalState1" (inside E12)
E19. Activity "entry" (inside E11)
E20. Activity "exit" (inside E11)
E21. FinalState "FinalState1" (inside E6)
E22. Activity "entry" (inside E5)
E23. FinalState "FinalState1" (inside E2)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E7 "T2"
R3. Transition from E5 to E7 "T3"
R4. Transition from E5 to E23 "T4"
R5. Transition from E8 to E9 "T1.1"
R6. Transition from E9 to E11 "T1.2"
R7. Transition from E7 to E11 "T1.4"
R8. Transition from E11 to E21 "T1.3"
R9. Transition from E13 to E14 "T1.2.1"
R10. Transition from E14 to E16 "T1.2.2"
R11. Transition from E16 to E18 "T1.2.3"
