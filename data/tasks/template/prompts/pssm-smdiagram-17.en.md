Draw the following UML diagram in UML XMI. It has 13 elements and 7 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Exit002_Test$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "wait" (inside E2)
E5. State "S1" (inside E2)
E6. Region "Region1" (inside E5)
E7. Pseudostate with kind=initial "Initial1" (inside E6)
E8. State "S1.1" (inside E6)
E9. Region "Region2" (inside E5)
E10. Pseudostate with kind=initial "Initial1" (inside E9)
E11. State "S2.1" (inside E9)
E12. Pseudostate with kind=exitPoint "ExitPoint1" (inside E5)
E13. FinalState "FS1" (inside E2)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E5 "T2"
R3. Transition from E7 to E8 "T1.1"
R4. Transition from E8 to E12 "T1.2"
R5. Transition from E11 to E12 "T2.2"
R6. Transition from E10 to E11 "T2.1"
R7. Transition from E12 to E13 "T3"
