Draw the following UML diagram in UML XMI. It has 11 elements and 4 relationships.
Title: SM_Entering_009_Test

Elements:
E1. StateMachine "Entering009_Test$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "S1" (inside E2)
E5. Region "Region1" (inside E4)
E6. State "S1.1" (inside E5)
E7. Activity "entry" (inside E6)
E8. FinalState "FS1" (inside E5)
E9. Pseudostate with kind=entryPoint "EntryPoint1" (inside E4)
E10. Activity "entry" (inside E4)
E11. State "waiting" (inside E2)

Relationships:
R1. Transition from E11 to E9 "T2"
R2. Transition from E9 to E6 "T1.1"
R3. Transition from E6 to E8 "T1.2"
R4. Transition from E3 to E11 "T1"
