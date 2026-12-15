Draw the following UML diagram in UML XMI. It has 15 elements and 5 relationships.
Title: Entering_005_Test

Elements:
E1. StateMachine "Entering005_Test$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "S1" (inside E2)
E5. Region "Region1" (inside E4)
E6. State "S1.1" (inside E5)
E7. Region "Region1" (inside E6)
E8. State "S1.1.1" (inside E7)
E9. Activity "entry" (inside E8)
E10. Pseudostate with kind=initial "Initial1" (inside E7)
E11. FinalState "FS1.1.1" (inside E7)
E12. Activity "entry" (inside E6)
E13. Pseudostate with kind=initial "Initial1" (inside E5)
E14. Activity "entry" (inside E4)
E15. State "waiting" (inside E2)

Relationships:
R1. Transition from E13 to E6 "T1.1"
R2. Transition from E3 to E15 "T1"
R3. Transition from E10 to E8 "T1.1.1"
R4. Transition from E8 to E11 "T1.1.2"
R5. Transition from E15 to E8 "T2"
