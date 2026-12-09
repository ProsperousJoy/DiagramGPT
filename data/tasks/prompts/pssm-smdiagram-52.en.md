Draw the following UML diagram in UML XMI. It has 25 elements and 14 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Event016_Test_B$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "wait" (inside E2)
E5. State "S1" (inside E2)
E6. Region "Region1" (inside E5)
E7. Pseudostate with kind=initial "Initial1" (inside E6)
E8. State "S1.1" (inside E6)
E9. State "S1.2" (inside E6)
E10. Activity "exit" (inside E9)
E11. Region "Region2" (inside E5)
E12. Pseudostate with kind=initial "Initial1" (inside E11)
E13. State "S2.1" (inside E11)
E14. Region "Region1" (inside E13)
E15. Pseudostate with kind=initial "Initial1" (inside E14)
E16. State "S2.1.1" (inside E14)
E17. FinalState "FinalState1" (inside E14)
E18. Region "Region2" (inside E13)
E19. Pseudostate with kind=initial "Initial1" (inside E18)
E20. State "S2.2.1" (inside E18)
E21. FinalState "FinalState1" (inside E18)
E22. Activity "exit" (inside E13)
E23. State "S2.2" (inside E11)
E24. Activity "exit" (inside E5)
E25. FinalState "FinalState1" (inside E2)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E5 "T2"
R3. Transition from E7 to E8 "T1.1"
R4. Transition from E8 to E9 "T1.2"
R5. Transition from E8 to E9 "T1.3"
R6. Transition from E12 to E13 "T2.1"
R7. Transition from E15 to E16 "T2.1.1"
R8. Transition from E19 to E20 "T2.2.1"
R9. Transition from E16 to E17 "T2.1.2"
R10. Transition from E20 to E21 "T2.2.2"
R11. Transition from E13 to E23 "T2.2"
R12. Transition from E13 to E23 "T2.3"
R13. Transition from E5 to E25 "T3"
R14. Transition from E13 to E23 "T2.4"
