Draw the following UML diagram in UML XMI. It has 20 elements and 8 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Transition011_Test_D$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "wait" (inside E2)
E5. State "S1" (inside E2)
E6. Region "Region1" (inside E5)
E7. Pseudostate with kind=initial "Initial1" (inside E6)
E8. State "S1.1" (inside E6)
E9. Activity "entry" (inside E8)
E10. Activity "exit" (inside E8)
E11. FinalState "FinalState1" (inside E6)
E12. Region "Region2" (inside E5)
E13. Pseudostate with kind=initial "Initial1" (inside E12)
E14. State "S2.1" (inside E12)
E15. Activity "entry" (inside E14)
E16. Activity "exit" (inside E14)
E17. FinalState "FinalState1" (inside E12)
E18. Pseudostate with kind=exitPoint "ExitPoint1" (inside E5)
E19. Activity "exit" (inside E5)
E20. FinalState "FinalState1" (inside E2)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E5 to E18 "T3"
R3. Transition from E7 to E8 "T1.1"
R4. Transition from E8 to E11 "T1.2"
R5. Transition from E13 to E14 "T2.1"
R6. Transition from E14 to E17 "T2.2"
R7. Transition from E4 to E5 "T2"
R8. Transition from E18 to E20 "T4"
