Draw the following UML diagram in UML XMI. It has 22 elements and 10 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Deferred004_Test_B$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "wait" (inside E2)
E5. State "S1" (inside E2)
E6. Region "Region1" (inside E5)
E7. Pseudostate with kind=initial "Initial1" (inside E6)
E8. State "S1.1" (inside E6)
E9. Region "Region1" (inside E8)
E10. Pseudostate with kind=initial "Initial1" (inside E9)
E11. State "S1.1.1" (inside E9)
E12. Activity "exit" (inside E11)
E13. FinalState "FinalState1" (inside E9)
E14. Activity "exit" (inside E8)
E15. FinalState "FinalState1" (inside E6)
E16. Region "Region2" (inside E5)
E17. Pseudostate with kind=initial "Initial1" (inside E16)
E18. State "S2.1" (inside E16)
E19. Activity "exit" (inside E18)
E20. FinalState "FinalState1" (inside E16)
E21. Activity "exit" (inside E5)
E22. FinalState "FinalState1" (inside E2)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E5 "T2"
R3. Transition from E7 to E8 "T1.1"
R4. Transition from E10 to E11 "T1.1.1"
R5. Transition from E11 to E13 "T1.1.2"
R6. Transition from E17 to E18 "T2.1"
R7. Transition from E18 to E20 "T2.2"
R8. Transition from E5 to E22 "T3"
R9. Transition from E8 to E15 "T1.2"
R10. Transition from E18 to E20 "T2.3"
