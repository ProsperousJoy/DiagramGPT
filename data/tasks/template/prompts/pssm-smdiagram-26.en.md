Draw the following UML diagram in UML XMI. It has 19 elements and 9 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Entry002_Test_E$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "wait" (inside E2)
E5. State "S1" (inside E2)
E6. Region "Region1" (inside E5)
E7. State "S1.1" (inside E6)
E8. Activity "entry" (inside E7)
E9. FinalState "FSR1" (inside E6)
E10. Region "Region2" (inside E5)
E11. State "S2.1" (inside E10)
E12. Activity "entry" (inside E11)
E13. FinalState "FSR2" (inside E10)
E14. Pseudostate with kind=entryPoint "EntryPoint1" (inside E5)
E15. Activity "entry" (inside E5)
E16. FinalState "FS1" (inside E2)
E17. State "S2" (inside E2)
E18. Activity "entry" (inside E17)
E19. Activity "exit" (inside E17)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E14 "T2"
R3. Transition from E14 to E7 "T1.1"
R4. Transition from E14 to E11 "T2.1"
R5. Transition from E7 to E9 "T1.2"
R6. Transition from E11 to E13 "T2.2"
R7. Transition from E5 to E16 "T3"
R8. Transition from E4 to E17 "T4"
R9. Transition from E17 to E16 "T5"
