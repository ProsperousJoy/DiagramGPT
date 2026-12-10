Draw the following UML diagram in UML XMI. It has 27 elements and 15 relationships.
Title: SmDiagram

Elements:
E1. StateMachine "Standalone001_Test"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "wait" (inside E2)
E5. State "S1" (inside E2)
E6. Region "Region1" (inside E5)
E7. Pseudostate with kind=initial "Initial1" (inside E6)
E8. State "S1.2" (inside E6)
E9. Activity "entry" (inside E8)
E10. State "S1.3" (inside E6)
E11. Activity "entry" (inside E10)
E12. State "S1.1" (inside E6)
E13. Pseudostate with kind=choice "Choice1" (inside E6)
E14. Pseudostate with kind=exitPoint "ExitPoint1" (inside E5)
E15. FinalState "FS1" (inside E2)
E16. State "S2" (inside E2)
E17. Region "Region1" (inside E16)
E18. Pseudostate with kind=initial "Initial1" (inside E17)
E19. State "S2.1" (inside E17)
E20. Activity "entry" (inside E19)
E21. FinalState "FSR1" (inside E17)
E22. Region "Region2" (inside E16)
E23. Pseudostate with kind=initial "Initial1" (inside E22)
E24. State "S2.2" (inside E22)
E25. Activity "doActivity" (inside E24)
E26. FinalState "FSR2" (inside E22)
E27. Pseudostate with kind=entryPoint "EntryPoint1" (inside E16)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E5 "T2"
R3. Transition from E7 to E12 "T1.1"
R4. Transition from E12 to E8 "T1.2"
R5. Transition from E12 to E10 "T1.3"
R6. Transition from E8 to E13 "T1.4"
R7. Transition from E10 to E13 "T1.5"
R8. Transition from E13 to E14 "T1.7"
R9. Transition from E13 to E12 "T1.6"
R10. Transition from E14 to E27 "T3"
R11. Transition from E16 to E15 "T4"
R12. Transition from E18 to E19 "T1.1"
R13. Transition from E19 to E21 "T1.2"
R14. Transition from E23 to E24 "T2.1"
R15. Transition from E24 to E26 "T2.2"
