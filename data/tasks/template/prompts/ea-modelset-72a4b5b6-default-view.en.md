Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 28 elements and 33 relationships.
Title: Default View

Elements:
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
E24. ApplicationComponent "WFM Engine(s)" (inside E19)
E25. DataObject "Workflow Relevant Data"
E26. ApplicationComponent "Invoked Application(s)"
E27. ApplicationFunction "Workflow Execution Runtime"
E28. DataObject "Workflow Control Data"

Relationships:
R1. Assignment from E22 to E21
R2. Realization from E20 to E8
R3. Serving from E10 to E7
R4. Access with accessType=Write from E19 to E18
R5. Realization from E19 to E23
R6. Serving from E19 to E15
R7. Assignment from E19 to E27
R8. Access with accessType=Write from E24 to E28
R9. Access with accessType=Write from E21 to E20
R10. Realization from E21 to E10
R11. Access with accessType=Write from E27 to E20
R12. Realization from E27 to E11
R13. Serving from E11 to E7
R14. Access with accessType=Write from E26 to E25
R15. Realization from E25 to E9
R16. Assignment from E17 to E16
R17. Realization from E17 to E23
R18. Realization from E18 to E4
R19. Access with accessType=Write from E16 to E18
R20. Realization from E16 to E12
R21. Serving from E12 to E6
R22. Triggering from E23 to E26
R23. Assignment from E15 to E14
R24. Realization from E14 to E13
R25. Access with accessType=Write from E14 to E20
R26. Access with accessType=Write from E14 to E25
R27. Serving from E13 to E5
R28. Serving from E7 to E1
R29. Access with accessType=Write from E7 to E8
R30. Serving from E6 to E2
R31. Access with accessType=Write from E6 to E4
R32. Serving from E5 to E3
R33. Access with accessType=Write from E5 to E9
