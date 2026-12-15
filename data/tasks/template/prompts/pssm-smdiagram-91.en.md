Draw the following UML diagram in UML XMI. It has 15 elements and 9 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Entry002_Test_F$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "S1" (inside E2)
E5. Region "Region1" (inside E4)
E6. State "S1.1" (inside E5)
E7. Activity "entry" (inside E6)
E8. State "S1.2" (inside E5)
E9. Activity "entry" (inside E8)
E10. FinalState "FinalState1" (inside E5)
E11. Pseudostate with kind=entryPoint "EntryPoint1" (inside E4)
E12. Activity "entry" (inside E4)
E13. State "wait" (inside E2)
E14. FinalState "FinalState1" (inside E2)
E15. State "S2" (inside E2)

Relationships:
R1. Transition from E3 to E13 "T1"
R2. Transition from E13 to E11 "T2"
R3. Transition from E11 to E6 "T1.1"
R4. Transition from E11 to E8 "T1.2"
R5. Transition from E6 to E10 "T1.3"
R6. Transition from E8 to E10 "T1.4"
R7. Transition from E4 to E14 "T3"
R8. Transition from E13 to E15 "T4"
R9. Transition from E15 to E14 "T5"
