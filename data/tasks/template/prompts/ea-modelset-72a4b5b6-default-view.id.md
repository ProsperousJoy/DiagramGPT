Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 28 elemen dan 33 hubungan.
Judul: Default View

Elemen:
E1. BusinessRole "WFM User(s)"
E2. BusinessRole "Workflow Participants"
E3. BusinessRole "Supervisior(s)"
E4. BusinessObject "Worklist Data"
E5. BusinessProcess "Operation Supervision"
E6. BusinessProcess "Workflow Interaction"
E7. BusinessProcess "Modelling and Excecution"
E8. BusinessObject "Process Definition"
E9. BusinessObject "Case Data"
E10. ApplicationService "Workflow Modelling"
E11. ApplicationService "Workflow Execution"
E12. ApplicationService "Workflow Participant Interaction"
E13. ApplicationService "Supervise Operations"
E14. ApplicationFunction "Supervisory Functions"
E15. ApplicationComponent "Supervisory Operations"
E16. ApplicationFunction "Worklist Handling"
E17. ApplicationComponent "Worklist handler"
E18. DataObject "Worklist"
E19. ApplicationComponent "Workflow Enactment Software"
E20. DataObject "Process Definition Data"
E21. ApplicationFunction "Prozess Modelling"
E22. ApplicationComponent "Process Definition Tool"
E23. ApplicationService "Invoke Application"
E24. ApplicationComponent "WFM Engine(s)" (di dalam E19)
E25. DataObject "Workflow Relevant Data"
E26. ApplicationComponent "Invoked Application(s)"
E27. ApplicationFunction "Workflow Execution Runtime"
E28. DataObject "Workflow Control Data"

Hubungan:
R1. Assignment dari E22 ke E21
R2. Realization dari E20 ke E8
R3. Serving dari E10 ke E7
R4. Access dengan accessType=Write dari E19 ke E18
R5. Realization dari E19 ke E23
R6. Serving dari E19 ke E15
R7. Assignment dari E19 ke E27
R8. Access dengan accessType=Write dari E24 ke E28
R9. Access dengan accessType=Write dari E21 ke E20
R10. Realization dari E21 ke E10
R11. Access dengan accessType=Write dari E27 ke E20
R12. Realization dari E27 ke E11
R13. Serving dari E11 ke E7
R14. Access dengan accessType=Write dari E26 ke E25
R15. Realization dari E25 ke E9
R16. Assignment dari E17 ke E16
R17. Realization dari E17 ke E23
R18. Realization dari E18 ke E4
R19. Access dengan accessType=Write dari E16 ke E18
R20. Realization dari E16 ke E12
R21. Serving dari E12 ke E6
R22. Triggering dari E23 ke E26
R23. Assignment dari E15 ke E14
R24. Realization dari E14 ke E13
R25. Access dengan accessType=Write dari E14 ke E20
R26. Access dengan accessType=Write dari E14 ke E25
R27. Serving dari E13 ke E5
R28. Serving dari E7 ke E1
R29. Access dengan accessType=Write dari E7 ke E8
R30. Serving dari E6 ke E2
R31. Access dengan accessType=Write dari E6 ke E4
R32. Serving dari E5 ke E3
R33. Access dengan accessType=Write dari E5 ke E9
