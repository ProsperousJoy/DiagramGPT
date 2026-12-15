Draw the following UML diagram in UML XMI. It has 29 elements and 13 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Transition023_Test$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "wait" (inside E2)
E5. State "S1" (inside E2)
E6. Region "Region1" (inside E5)
E7. State "S1.1" (inside E6)
E8. Activity "entry" (inside E7)
E9. Activity "exit" (inside E7)
E10. Pseudostate with kind=initial "Initial1" (inside E6)
E11. Pseudostate with kind=exitPoint "ExitPoint1" (inside E5)
E12. Pseudostate with kind=entryPoint "EntryPoint1" (inside E5)
E13. Activity "entry" (inside E5)
E14. Activity "exit" (inside E5)
E15. FinalState "FinalState1" (inside E2)
E16. State "S2" (inside E2)
E17. Region "Region1" (inside E16)
E18. Pseudostate with kind=junction "Junction1" (inside E17)
E19. State "S2.1" (inside E17)
E20. Activity "entry" (inside E19)
E21. FinalState "FinalState1" (inside E17)
E22. Region "Region2" (inside E16)
E23. State "S2.2" (inside E22)
E24. Activity "entry" (inside E23)
E25. FinalState "FinalState1" (inside E22)
E26. Activity "entry" (inside E16)
E27. Activity "exit" (inside E16)
E28. Pseudostate with kind=fork "Fork1" (inside E2)
E29. State "end" (inside E2)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E7 "T2"
R3. Transition from E7 to E11 "T1.2"
R4. Transition from E11 to E12 "T3"
R5. Transition from E10 to E7 "T1.1"
R6. Transition from E7 to E28 "T1.3"
R7. Transition from E28 to E23 "T5"
R8. Transition from E28 to E18 "T4"
R9. Transition from E18 to E19 "T2.2"
R10. Transition from E19 to E21 "T2.3"
R11. Transition from E23 to E25 "T2.4"
R12. Transition from E18 to E29 "T2.1"
R13. Transition from E29 to E15 "T6"
