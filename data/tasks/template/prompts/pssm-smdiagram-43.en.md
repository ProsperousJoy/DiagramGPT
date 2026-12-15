Draw the following UML diagram in UML XMI. It has 16 elements and 6 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Final001_Test$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "S1.1" (inside E2)
E5. Region "Region1" (inside E4)
E6. Pseudostate with kind=initial "Initial1" (inside E5)
E7. State "S1.1.1" (inside E5)
E8. Activity "exit" (inside E7)
E9. FinalState "FinalState1" (inside E5)
E10. Activity "exit" (inside E4)
E11. FinalState "FinalState1" (inside E2)
E12. Region "Region2" (inside E1)
E13. Pseudostate with kind=initial "Initial1" (inside E12)
E14. State "S2.1" (inside E12)
E15. Activity "exit" (inside E14)
E16. FinalState "FinalState1" (inside E12)

Relationships:
R1. Transition from E3 to E4 "T1.1"
R2. Transition from E13 to E14 "T2.1"
R3. Transition from E6 to E7 "T1.1.1"
R4. Transition from E7 to E9 "T1.1.2"
R5. Transition from E4 to E11 "T1.2"
R6. Transition from E14 to E16 "T2.2"
