Draw the following UML diagram in UML XMI. It has 14 elements and 11 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Junction006_Test$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "S1" (inside E2)
E5. Region "Region1" (inside E4)
E6. Pseudostate with kind=junction "Junction1" (inside E5)
E7. State "S1.2" (inside E5)
E8. State "S1.3" (inside E5)
E9. Pseudostate with kind=junction "Junction2" (inside E5)
E10. FinalState "FinalState1" (inside E5)
E11. Pseudostate with kind=entryPoint "EntryPoint1" (inside E4)
E12. Pseudostate with kind=exitPoint "ExitPoint1" (inside E4)
E13. State "wait" (inside E2)
E14. FinalState "FinalState1" (inside E2)

Relationships:
R1. Transition from E3 to E13 "T1"
R2. Transition from E13 to E11 "T2"
R3. Transition from E11 to E6 "T1.1"
R4. Transition from E6 to E7 "T1.2"
R5. Transition from E6 to E8 "T1.3"
R6. Transition from E8 to E9 "T1.5"
R7. Transition from E9 to E12 "T1.7"
R8. Transition from E7 to E10 "T1.4"
R9. Transition from E9 to E10 "T1.6"
R10. Transition from E12 to E14 "T3"
R11. Transition from E4 to E14 "T4"
