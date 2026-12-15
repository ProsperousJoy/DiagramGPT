Draw the following UML diagram in UML XMI. It has 20 elements and 9 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Event019_Test_E$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "S1" (inside E2)
E5. Region "Region1" (inside E4)
E6. Pseudostate with kind=initial "Initial1" (inside E5)
E7. State "S1.1" (inside E5)
E8. Activity "entry" (inside E7)
E9. FinalState "FinalState1" (inside E5)
E10. Region "Region2" (inside E4)
E11. Pseudostate with kind=initial "Initial1" (inside E10)
E12. State "S2.1" (inside E10)
E13. Region "Region1" (inside E12)
E14. Pseudostate with kind=initial "Initial1" (inside E13)
E15. State "S2.1.1" (inside E13)
E16. Activity "entry" (inside E15)
E17. FinalState "FinalState1" (inside E13)
E18. FinalState "FinalState1" (inside E10)
E19. State "wait" (inside E2)
E20. FinalState "FinalState1" (inside E2)

Relationships:
R1. Transition from E3 to E19 "T1"
R2. Transition from E19 to E4 "T2"
R3. Transition from E6 to E7 "T1.1"
R4. Transition from E11 to E12 "T2.1"
R5. Transition from E12 to E18 "T2.2"
R6. Transition from E7 to E9 "T1.2"
R7. Transition from E4 to E20 "T3"
R8. Transition from E14 to E15 "T2.1.1"
R9. Transition from E15 to E17 "T2.1.2"
