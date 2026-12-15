Draw the following UML diagram in UML XMI. It has 14 elements and 6 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Transition011_Test_B$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "S1" (inside E2)
E5. Region "Region1" (inside E4)
E6. Pseudostate with kind=initial "Initial1" (inside E5)
E7. State "S1.1" (inside E5)
E8. Activity "entry" (inside E7)
E9. FinalState "FinalState1" (inside E5)
E10. Pseudostate with kind=entryPoint "EntryPoint1" (inside E4)
E11. Activity "entry" (inside E4)
E12. Activity "exit" (inside E4)
E13. State "wait" (inside E2)
E14. FinalState "FinalState1" (inside E2)

Relationships:
R1. Transition from E3 to E13 "T1"
R2. Transition from E13 to E10 "T2"
R3. Transition from E6 to E7 "T1.1"
R4. Transition from E10 to E4 "T1.3"
R5. Transition from E7 to E9 "T1.2"
R6. Transition from E4 to E14 "T3"
