Draw the following UML diagram in UML XMI. It has 13 elements and 5 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Redefinition001_Test_Redefinition$behavior$2"
E2. Region "Region1" (inside E1)
E3. State "S2" (inside E2)
E4. Region "Region1" (inside E3)
E5. Pseudostate with kind=initial "Initial1" (inside E4)
E6. State "S2.1" (inside E4)
E7. State "S2.2" (inside E4)
E8. FinalState "FinalState1" (inside E4)
E9. Activity "entry" (inside E3)
E10. State "S3" (inside E2)
E11. Activity "entry" (inside E10)
E12. State "S4" (inside E2)
E13. Activity "entry" (inside E12)

Relationships:
R1. Transition from E10 to E12 "T4"
R2. Transition from E12 to E3 "T5"
R3. Transition from E5 to E6 "T2.1"
R4. Transition from E6 to E7 "T2.2"
R5. Transition from E7 to E8 "T2.3"
