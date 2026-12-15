Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 24 elements and 27 relationships.
Title: Relationships

Elements:
E1. BusinessProcess "Business Process B"
E2. BusinessCollaboration "Business Collaboration"
E3. BusinessRole "Business Role A"
E4. BusinessActor "Business Actor"
E5. BusinessProcess "Business Process A"
E6. BusinessProcess "Business Process D"
E7. AndJunction "Junction"
E8. OrJunction "Junction"
E9. BusinessProcess "Business Process C"
E10. BusinessRole "Business Role B"
E11. Grouping "Group"
E12. ApplicationComponent "Application Component B"
E13. ApplicationCollaboration "Application Collaboration"
E14. ApplicationComponent "Application Component A"
E15. ApplicationService "Application Service A" (inside E11)
E16. ApplicationComponent "Application Component C"
E17. DataObject "Data Object"
E18. Label "Teste"
E19. Artifact "Deploy A"
E20. Grouping "Grouping"
E21. Device "Device A"
E22. Driver "Driver" (inside E20)
E23. Goal "Goal" (inside E20)
E24. Node "Node A"

Relationships:
R1. Influence from E22 to E23
R2. Assignment from E4 to E3
R3. Triggering from E4 to E5
R4. Serving from E14 to E4
R5. Flow from E13 to E14
R6. Access with accessType=Access from E13 to E17
R7. Access with accessType=Access from E14 to E17
R8. Triggering from E5 to E7
R9. Triggering from E7 to E1
R10. Triggering from E7 to E9
R11. Composition from E12 to E16
R12. Association from E5 to E12
R13. Realization from E12 to E15
R14. Aggregation from E2 to E3
R15. Line from E16 to E18
R16. Specialization from E10 to E3
R17. Triggering from E1 to E8
R18. Triggering from E8 to E6
R19. Triggering from E9 to E8
R20. Association from E12 to E14
R21. Access with accessType=Access from E16 to E17
R22. Access with accessType=Access from E12 to E17
R23. Serving from E15 to E16
R24. Serving from E14 to E15
R25. Realization from E19 to E14
R26. Assignment from E21 to E19
R27. Composition from E24 to E21
