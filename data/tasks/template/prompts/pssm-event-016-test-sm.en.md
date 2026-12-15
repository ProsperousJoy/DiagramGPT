Draw the following UML diagram in UML XMI. It has 11 elements and 6 relationships.
Title: Event_016_Test_SM

Elements:
E1. StateMachine "Event016_Test_A$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "S1" (inside E2)
E5. Region "Region1" (inside E4)
E6. Pseudostate with kind=initial "Initial1" (inside E5)
E7. State "S1.1" (inside E5)
E8. FinalState "FS1.1" (inside E5)
E9. State "S2" (inside E2)
E10. FinalState "FS1" (inside E2)
E11. State "wait" (inside E2)

Relationships:
R1. Transition from E3 to E11 "T1"
R2. Transition from E6 to E7 "T1.1"
R3. Transition from E7 to E8 "T1.2"
R4. Transition from E4 to E9 "T3"
R5. Transition from E9 to E10 "T4"
R6. Transition from E11 to E4 "T2"
