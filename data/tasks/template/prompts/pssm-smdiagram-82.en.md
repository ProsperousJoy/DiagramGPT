Draw the following UML diagram in UML XMI. It has 25 elements and 14 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Junction005_Test$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "S1" (inside E2)
E5. Region "Region1" (inside E4)
E6. Pseudostate with kind=initial "Initial1" (inside E5)
E7. State "S1.1" (inside E5)
E8. Activity "entry" (inside E7)
E9. Pseudostate with kind=junction "Junction1" (inside E5)
E10. State "S1.2" (inside E5)
E11. Activity "exit" (inside E10)
E12. FinalState "FinalState1" (inside E5)
E13. Region "Region2" (inside E4)
E14. Pseudostate with kind=initial "Initial1" (inside E13)
E15. Pseudostate with kind=junction "Junction1" (inside E13)
E16. State "S2.1" (inside E13)
E17. Activity "entry" (inside E16)
E18. State "S2.2" (inside E13)
E19. Activity "entry" (inside E18)
E20. Pseudostate with kind=junction "Junction2" (inside E13)
E21. Activity "entry" (inside E4)
E22. Activity "exit" (inside E4)
E23. State "wait" (inside E2)
E24. FinalState "FinalState1" (inside E2)
E25. State "S2" (inside E2)

Relationships:
R1. Transition from E6 to E7 "T1.1"
R2. Transition from E3 to E23 "T1"
R3. Transition from E23 to E9 "T2"
R4. Transition from E9 to E7 "T1.2"
R5. Transition from E9 to E10 "T1.3"
R6. Transition from E10 to E12 "T1.4"
R7. Transition from E14 to E15 "T2.1"
R8. Transition from E15 to E16 "T2.2"
R9. Transition from E15 to E18 "T2.3"
R10. Transition from E16 to E20 "T2.4"
R11. Transition from E18 to E20 "T2.5"
R12. Transition from E20 to E24 "T2.6"
R13. Transition from E23 to E25 "T3"
R14. Transition from E25 to E24 "T4"
