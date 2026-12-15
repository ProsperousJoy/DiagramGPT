Draw the following UML diagram in UML XMI. It has 25 elements and 8 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Terminate002_Test$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "wait" (inside E2)
E5. State "S1" (inside E2)
E6. Region "Region1" (inside E5)
E7. Pseudostate with kind=initial "Initial1" (inside E6)
E8. State "S1.1" (inside E6)
E9. Activity "entry" (inside E8)
E10. Activity "exit" (inside E8)
E11. Activity "doActivity" (inside E8)
E12. FinalState "FinalState1" (inside E6)
E13. Region "Region2" (inside E5)
E14. Pseudostate with kind=initial "Initial1" (inside E13)
E15. State "S2.1" (inside E13)
E16. Activity "entry" (inside E15)
E17. Pseudostate with kind=terminate "Terminate1" (inside E13)
E18. Region "Region3" (inside E5)
E19. Pseudostate with kind=initial "Initial1" (inside E18)
E20. State "S3.1" (inside E18)
E21. Activity "entry" (inside E20)
E22. FinalState "FinalState1" (inside E18)
E23. Activity "entry" (inside E5)
E24. Activity "exit" (inside E5)
E25. Activity "doActivity" (inside E5)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E5 "T2"
R3. Transition from E7 to E8 "T1.1"
R4. Transition from E8 to E12 "T1.2"
R5. Transition from E15 to E17 "T2.2"
R6. Transition from E14 to E15 "T2.1"
R7. Transition from E19 to E20 "T3.1"
R8. Transition from E20 to E22 "T3.2"
