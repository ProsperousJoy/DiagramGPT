Draw the following UML diagram in UML XMI. It has 21 elements and 29 relationships.
Title: DVD Player

Elements:
E1. StateMachine "StateMachine1"
E2. Region "Region1" (inside E1)
E3. State (no label) (inside E2)
E4. Activity "LED einschalten" (inside E3)
E5. FinalState "Aus" (inside E2)
E6. State "An" (inside E2)
E7. Region "Region1" (inside E6)
E8. Pseudostate with kind=initial (no label) (inside E7)
E9. State "Titelmenue" (inside E7)
E10. Activity "Clip anzeigen" (inside E9)
E11. State "Abspielen" (inside E7)
E12. Activity "Abspielen stoppen" (inside E11)
E13. State "Pausiert" (inside E7)
E14. State "Sprachauswahl" (inside E7)
E15. State "Extras" (inside E7)
E16. State "Szenenauswahl" (inside E7)
E17. State "Menue" (inside E7)
E18. Activity "Menue anzeigen" (inside E17)
E19. State "Bestaetigt" (inside E7)
E20. Pseudostate with kind=initial (no label) (inside E2)
E21. State "A" (inside E2)

Relationships:
R1. Transition from E20 to E3
R2. Transition from E3 to E6
R3. Transition from E8 to E9
R4. Transition from E15 to E19
R5. Transition from E11 to E17
R6. Transition from E14 to E19
R7. Transition from E9 to E14
R8. Transition from E9 to E16
R9. Transition from E11 to E13
R10. Transition from E16 to E19
R11. Transition from E9 to E15
R12. Transition from E19 to E11
R13. Transition from E17 to E19
R14. Transition from E9 to E3
R15. Transition from E14 to E3
R16. Transition from E16 to E3
R17. Transition from E13 to E3
R18. Transition from E11 to E3
R19. Transition from E17 to E3
R20. Transition from E19 to E3
R21. Transition from E15 to E3
R22. Transition from E3 to E5
R23. Transition from E11 to E9
R24. Transition from E16 to E9
R25. Transition from E14 to E9
R26. Transition from E15 to E9
R27. Transition from E11 to E9
R28. Transition from E9 to E11
R29. Transition from E13 to E11
