Draw the following UML diagram in UML XMI. It has 30 elements and 13 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "History002_Test_B$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "wait" (inside E2)
E5. State "S1" (inside E2)
E6. Region "Region1" (inside E5)
E7. Pseudostate with kind=initial "Initial1" (inside E6)
E8. State "S1.1" (inside E6)
E9. Activity "exit" (inside E8)
E10. State "S1.2" (inside E6)
E11. Activity "entry" (inside E10)
E12. FinalState "FinalState1" (inside E6)
E13. Region "Region2" (inside E5)
E14. Pseudostate with kind=initial "Initial1" (inside E13)
E15. Pseudostate with kind=shallowHistory "ShallowHistory1" (inside E13)
E16. State "S2.1" (inside E13)
E17. Activity "exit" (inside E16)
E18. State "S2.2" (inside E13)
E19. Region "Region1" (inside E18)
E20. Pseudostate with kind=initial "Initial1" (inside E19)
E21. State "S2.2.1" (inside E19)
E22. Activity "exit" (inside E21)
E23. State "S2.2.2" (inside E19)
E24. Activity "entry" (inside E23)
E25. FinalState "FinalState1" (inside E19)
E26. Activity "entry" (inside E18)
E27. FinalState "FinalState1" (inside E13)
E28. Activity "entry" (inside E5)
E29. Activity "exit" (inside E5)
E30. FinalState "FinalState1" (inside E2)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E5 "T2"
R3. Transition from E7 to E8 "T1.1"
R4. Transition from E8 to E10 "T1.2"
R5. Transition from E10 to E12 "T1.3"
R6. Transition from E5 to E30 "T4"
R7. Transition from E5 to E15 "T3"
R8. Transition from E14 to E16 "T2.1"
R9. Transition from E18 to E27 "T2.3"
R10. Transition from E16 to E18 "T2.2"
R11. Transition from E20 to E21 "T2.2.1"
R12. Transition from E21 to E23 "T2.2.2"
R13. Transition from E23 to E25 "T2.2.3"
