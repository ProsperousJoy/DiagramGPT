Draw the following UML diagram in UML XMI. It has 19 elements and 9 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Entry002_Test_B$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "wait" (inside E2)
E5. State "S1" (inside E2)
E6. Region "Region1" (inside E5)
E7. Pseudostate with kind=initial "Initial1" (inside E6)
E8. State "S2.1" (inside E6)
E9. Activity "entry" (inside E8)
E10. FinalState "FSR2" (inside E6)
E11. Region "Region2" (inside E5)
E12. Pseudostate with kind=initial "Initial1" (inside E11)
E13. State "S1.1" (inside E11)
E14. Activity "entry" (inside E13)
E15. State "S1.2" (inside E11)
E16. Activity "entry" (inside E15)
E17. FinalState "FSR1" (inside E11)
E18. Pseudostate with kind=entryPoint "EntryPoint1" (inside E5)
E19. FinalState "FS1" (inside E2)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E18 "T2"
R3. Transition from E5 to E19 "T3"
R4. Transition from E12 to E13
R5. Transition from E13 to E15 "T1.1"
R6. Transition from E18 to E15 "T1.2"
R7. Transition from E7 to E8 "T2.1"
R8. Transition from E15 to E17 "T1.3"
R9. Transition from E8 to E10 "T2.2"
