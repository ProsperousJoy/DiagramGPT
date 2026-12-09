Draw the following UML diagram in UML XMI. It has 20 elements and 6 relationships.
Title: TransitionExecutionAlgorithmTest

Elements:
E1. StateMachine "TransitionExecutionAlgorithm_Test$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "S1" (inside E2)
E5. Region "Region1" (inside E4)
E6. State "S1.1" (inside E5)
E7. Activity "exit" (inside E6)
E8. Pseudostate with kind=initial "Initial1" (inside E5)
E9. Pseudostate with kind=exitPoint "ExitPoint1" (inside E4)
E10. Activity "exit" (inside E4)
E11. State "S2" (inside E2)
E12. Region "Region1" (inside E11)
E13. State "S2.1" (inside E12)
E14. Region "T1.1" (inside E13)
E15. State "S2.1.1" (inside E14)
E16. Activity "entry" (inside E15)
E17. Pseudostate with kind=entryPoint "EntryPoint1" (inside E13)
E18. Activity "entry" (inside E13)
E19. Activity "entry" (inside E11)
E20. State "Waiting" (inside E2)

Relationships:
R1. Transition from E3 to E20
R2. Transition from E17 to E15 "T2.1"
R3. Transition from E6 to E9 "T1.2"
R4. Transition from E8 to E6 "T1.1"
R5. Transition from E9 to E17 "T2"
R6. Transition from E20 to E4 "T1"
