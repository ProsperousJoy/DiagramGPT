Draw the following UML diagram in UML XMI. It has 18 elements and 10 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Event010_Test$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "waiting" (inside E2)
E5. State "S1" (inside E2)
E6. Region "Region1" (inside E5)
E7. Pseudostate with kind=initial "Initial1" (inside E6)
E8. State "S1.1" (inside E6)
E9. Activity "entry" (inside E8)
E10. State "S1.2" (inside E6)
E11. Activity "entry" (inside E10)
E12. State "S1.3" (inside E6)
E13. Activity "entry" (inside E12)
E14. FinalState "FinalState1" (inside E6)
E15. Activity "entry" (inside E5)
E16. State "S2" (inside E2)
E17. Activity "entry" (inside E16)
E18. FinalState "FinalState1" (inside E2)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E5 "T2"
R3. Transition from E4 to E16 "T3"
R4. Transition from E16 to E18 "T5"
R5. Transition from E5 to E18 "T4"
R6. Transition from E7 to E8 "T1.1"
R7. Transition from E8 to E10 "T1.2"
R8. Transition from E8 to E12 "T1.3"
R9. Transition from E10 to E14 "T1.4"
R10. Transition from E12 to E14 "T1.5"
