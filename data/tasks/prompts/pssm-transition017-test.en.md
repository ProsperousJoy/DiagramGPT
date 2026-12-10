Draw the following UML diagram in UML XMI. It has 20 elements and 9 relationships.
Title: Transition017_Test

Elements:
E1. StateMachine "Transition017_Test$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "waiting" (inside E2)
E5. State "S1" (inside E2)
E6. Region "Region2" (inside E5)
E7. Pseudostate with kind=initial "Initial1" (inside E6)
E8. FinalState "FinalState1" (inside E6)
E9. State "S2.1" (inside E6)
E10. Region "Region3" (inside E5)
E11. Pseudostate with kind=initial "Initial1" (inside E10)
E12. State "S3.1" (inside E10)
E13. Region "Region1" (inside E12)
E14. Pseudostate with kind=initial "Initial1" (inside E13)
E15. State "S3.1.1" (inside E13)
E16. FinalState "FinalState1" (inside E13)
E17. Activity "doActivity" (inside E12)
E18. FinalState "FinalState1" (inside E10)
E19. Activity "entry" (inside E5)
E20. FinalState "FinalState1" (inside E2)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E5 "T2"
R3. Transition from E7 to E9 "T2.1"
R4. Transition from E5 to E20 "T3"
R5. Transition from E9 to E8 "T2.2"
R6. Transition from E11 to E12 "T3.1"
R7. Transition from E12 to E18 "T3.2"
R8. Transition from E14 to E15 "T3.1.1"
R9. Transition from E15 to E16 "T3.1.2"
