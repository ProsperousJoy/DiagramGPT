Draw the following UML diagram in UML XMI. It has 23 elements and 10 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "History002_Test_A$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "wait" (inside E2)
E5. State "S1" (inside E2)
E6. Region "Region1" (inside E5)
E7. Pseudostate with kind=initial "Initial1" (inside E6)
E8. State "S1.1" (inside E6)
E9. Activity "exit" (inside E8)
E10. State "S1.2" (inside E6)
E11. Region "Region1" (inside E10)
E12. Pseudostate with kind=initial "Initial1" (inside E11)
E13. State "S1.2.1" (inside E11)
E14. Activity "exit" (inside E13)
E15. State "S1.2.2" (inside E11)
E16. Activity "entry" (inside E15)
E17. FinalState "FinalState1" (inside E11)
E18. Activity "entry" (inside E10)
E19. FinalState "FinalState1" (inside E6)
E20. Pseudostate with kind=shallowHistory "ShallowHistory1" (inside E6)
E21. Activity "entry" (inside E5)
E22. Activity "exit" (inside E5)
E23. FinalState "FinalState1" (inside E2)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E5 "T2"
R3. Transition from E7 to E8 "T1.1"
R4. Transition from E8 to E10 "T1.2"
R5. Transition from E12 to E13 "T1.2.1"
R6. Transition from E13 to E15 "T1.2.2"
R7. Transition from E15 to E17 "T1.2.3"
R8. Transition from E10 to E19 "T1.3"
R9. Transition from E5 to E20 "T3"
R10. Transition from E5 to E23 "T4"
