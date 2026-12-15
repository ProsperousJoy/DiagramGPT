Draw the following UML diagram in UML XMI. It has 15 elements and 9 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Event009_Test$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "waiting" (inside E2)
E5. State "S1" (inside E2)
E6. Region "Region1" (inside E5)
E7. Pseudostate with kind=initial "Initial1" (inside E6)
E8. State "S1.1" (inside E6)
E9. FinalState "FinalState1" (inside E6)
E10. Region "Region2" (inside E5)
E11. Pseudostate with kind=initial "Initial1" (inside E10)
E12. State "S1.2" (inside E10)
E13. FinalState "FinalState1" (inside E10)
E14. FinalState "FinalState1" (inside E2)
E15. State "invalid" (inside E2)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E5 "T2"
R3. Transition from E7 to E8 "T1.1"
R4. Transition from E8 to E9 "T1.2"
R5. Transition from E11 to E12 "T2.1"
R6. Transition from E12 to E13 "T2.2"
R7. Transition from E5 to E14 "T5"
R8. Transition from E5 to E15 "T3"
R9. Transition from E15 to E14 "T4"
