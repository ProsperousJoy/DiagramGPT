Draw the following UML diagram in UML XMI. It has 12 elements and 6 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Entry002_Test_C$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "wait" (inside E2)
E5. State "S1" (inside E2)
E6. Region "Region1" (inside E5)
E7. Pseudostate with kind=initial "Initial1" (inside E6)
E8. State "S1.1" (inside E6)
E9. FinalState "FS1" (inside E6)
E10. Pseudostate with kind=entryPoint "EntryPoint1" (inside E5)
E11. Activity "entry" (inside E5)
E12. FinalState "FS1" (inside E2)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E10 "T2"
R3. Transition from E5 to E12 "T3"
R4. Transition from E7 to E8 "T1.2"
R5. Transition from E10 to E8 "T1.1"
R6. Transition from E8 to E9 "T1.3"
