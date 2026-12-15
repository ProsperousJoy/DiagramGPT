Draw the following UML diagram in UML XMI. It has 21 elements and 11 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Fork001_Test$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "wait" (inside E2)
E5. State "S1" (inside E2)
E6. Region "Region1" (inside E5)
E7. State "S1.2" (inside E6)
E8. Activity "entry" (inside E7)
E9. Pseudostate with kind=initial "Initial1" (inside E6)
E10. Region "Region2" (inside E5)
E11. State "S1.1" (inside E10)
E12. Activity "entry" (inside E11)
E13. Pseudostate with kind=initial "Initial1" (inside E10)
E14. Region "Region3" (inside E5)
E15. Pseudostate with kind=initial "Initial1" (inside E14)
E16. State "S1.3" (inside E14)
E17. Activity "entry" (inside E16)
E18. Pseudostate with kind=exitPoint "ExitPoint1" (inside E5)
E19. Activity "entry" (inside E5)
E20. Pseudostate with kind=fork "Fork1" (inside E2)
E21. FinalState "FinalState1" (inside E2)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E20 "T2"
R3. Transition from E20 to E11 "T3"
R4. Transition from E13 to E11 "T1.1"
R5. Transition from E11 to E18 "T1.2"
R6. Transition from E20 to E7 "T4"
R7. Transition from E7 to E18 "T2.2"
R8. Transition from E9 to E7 "T2.1"
R9. Transition from E18 to E21 "T5"
R10. Transition from E15 to E16 "T3.1"
R11. Transition from E16 to E18 "T3.2"
