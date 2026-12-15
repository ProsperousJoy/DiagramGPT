Draw the following UML diagram in UML XMI. It has 30 elements and 14 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "History001_Test_C$behavior$1"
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
E15. State "S2.1" (inside E13)
E16. State "S2.2" (inside E13)
E17. Region "Region1" (inside E16)
E18. Pseudostate with kind=initial "Initial1" (inside E17)
E19. State "S2.2.1" (inside E17)
E20. Activity "exit" (inside E19)
E21. State "S2.2.2" (inside E17)
E22. Activity "entry" (inside E21)
E23. FinalState "FinalState1" (inside E17)
E24. Activity "entry" (inside E16)
E25. FinalState "FinalState1" (inside E13)
E26. Pseudostate with kind=deepHistory "DeepHistory1" (inside E13)
E27. Activity "entry" (inside E5)
E28. Activity "exit" (inside E5)
E29. State "S2" (inside E2)
E30. FinalState "FinalState1" (inside E2)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E7 to E8 "T1.1"
R3. Transition from E14 to E15 "T2.1"
R4. Transition from E15 to E16 "T2.2"
R5. Transition from E16 to E25
R6. Transition from E18 to E19 "T2.2.1"
R7. Transition from E19 to E21 "T2.2.2"
R8. Transition from E8 to E10 "T1.2"
R9. Transition from E10 to E12 "T1.3"
R10. Transition from E5 to E29 "T3"
R11. Transition from E29 to E26 "T4"
R12. Transition from E4 to E5 "T2"
R13. Transition from E21 to E23 "T2.2.3"
R14. Transition from E5 to E30 "T5"
