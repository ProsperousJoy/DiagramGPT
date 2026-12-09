Draw the following UML diagram in UML XMI. It has 20 elements and 19 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Junction003_Test$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "wait" (inside E2)
E5. State "S1" (inside E2)
E6. Region "Region1" (inside E5)
E7. Pseudostate with kind=initial "Initial1" (inside E6)
E8. Pseudostate with kind=junction "Junction1" (inside E6)
E9. State "S1.1" (inside E6)
E10. Pseudostate with kind=junction "Junction2" (inside E6)
E11. Pseudostate with kind=junction "Junction3" (inside E6)
E12. State "S1.6" (inside E6)
E13. Pseudostate with kind=junction "Junction4" (inside E6)
E14. State "S1.2" (inside E6)
E15. State "S1.3" (inside E6)
E16. State "S1.4" (inside E6)
E17. State "S1.5" (inside E6)
E18. Pseudostate with kind=junction "Junction5" (inside E6)
E19. FinalState "FinalState1" (inside E6)
E20. FinalState "FinalState1" (inside E2)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E5 "T2"
R3. Transition from E7 to E9 "T1.1"
R4. Transition from E9 to E8 "T1.2"
R5. Transition from E8 to E11 "T1.3"
R6. Transition from E10 to E12 "T1.4.2"
R7. Transition from E11 to E13 "T3.1.1"
R8. Transition from E13 to E14 "T3.1.1.1"
R9. Transition from E13 to E15 "T3.1.1.2"
R10. Transition from E11 to E16 "T3.1.2"
R11. Transition from E10 to E17 "T1.4.1"
R12. Transition from E14 to E18 "T1.5"
R13. Transition from E15 to E18 "T1.6"
R14. Transition from E16 to E18 "T1.7"
R15. Transition from E17 to E18 "T1.8"
R16. Transition from E12 to E18 "T1.9"
R17. Transition from E18 to E19 "T1.10"
R18. Transition from E5 to E20 "T3"
R19. Transition from E8 to E10 "T1.4"
