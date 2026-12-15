Draw the following UML diagram in UML XMI. It has 21 elements and 7 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Event018_Test$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "S1" (inside E2)
E5. Region "Region1" (inside E4)
E6. State "S1.1" (inside E5)
E7. Region "Region1" (inside E6)
E8. State "S1.1.1" (inside E7)
E9. Activity "exit" (inside E8)
E10. Pseudostate with kind=initial "Initial1" (inside E7)
E11. Activity "exit" (inside E6)
E12. Pseudostate with kind=initial "Initial1" (inside E5)
E13. Activity "exit" (inside E4)
E14. State "wait" (inside E2)
E15. State "S2" (inside E2)
E16. Region "Region1" (inside E15)
E17. State "S1.2" (inside E16)
E18. Activity "entry" (inside E17)
E19. FinalState "FS1.2" (inside E16)
E20. Activity "entry" (inside E15)
E21. FinalState "FS1" (inside E2)

Relationships:
R1. Transition from E3 to E14 "T1"
R2. Transition from E12 to E6 "T1.1"
R3. Transition from E14 to E4 "T2"
R4. Transition from E8 to E17 "T3"
R5. Transition from E17 to E19 "T1.1"
R6. Transition from E15 to E21 "T4"
R7. Transition from E10 to E8 "T1.1.1"
