Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 30 elements and 30 relationships.
Title: Metamodel View

Elements:
E1. Grouping "Business Architecture"
E2. Grouping "BPMN" (inside E1)
E3. Label "Capability (Domain) - Capability (Group) - Capability (assignment)" (inside E1)
E4. BusinessEvent "Event" (inside E2)
E5. Capability "Capability" (inside E1)
E6. Label "assignment" (inside E1)
E7. BusinessProcess "Business Process" (inside E2)
E8. BusinessService "Business Service" (inside E1)
E9. Label "Business Capability" (inside E1)
E10. Label "Activity" (inside E2)
E11. BusinessActor "Business Actor" (inside E1)
E12. Grouping "Data Architecture"
E13. Grouping "Application Architecture"
E14. Grouping "Technology Architecture"
E15. ApplicationService "Application Service" (inside E13)
E16. ApplicationFunction "Application Function" (inside E14)
E17. Artifact "Artifact" (inside E12)
E18. DataObject "Data Object" (inside E12)
E19. Label "Technology Component" (inside E14)
E20. Label "Application" (inside E13)
E21. Label "Digital Output" (inside E12)
E22. BusinessObject "<<InformationObject>>" (inside E12)
E23. ApplicationComponent "Application Component" (inside E14)
E24. Label "1..n" (inside E12)
E25. BusinessObject "Business Object" (inside E12)
E26. Label "Technology Platform" (inside E14)
E27. Label "1:1" (inside E12)
E28. Label "Entity" (inside E12)
E29. Label "n..m" (inside E12)
E30. Label "Metamodel Diagram"

Relationships:
R1. Line from E20 to E15
R2. Serving from E15 to E8
R3. Aggregation from E15 to E15
R4. Line from E26 to E23
R5. Assignment from E23 to E16
R6. Realization from E16 to E15
R7. Line from E19 to E16
R8. Line from E28 to E25
R9. Association from E25 to E25 "<<1To1>>"
R10. Association from E25 to E25
R11. Aggregation from E25 to E25
R12. Specialization from E22 to E25
R13. Aggregation from E22 to E25
R14. Association from E18 to E25
R15. Association from E17 to E25
R16. Line from E21 to E18
R17. Line from E10 to E7
R18. Access with accessType=ReadWrite from E7 to E17
R19. Realization from E7 to E5
R20. Triggering from E7 to E7
R21. Access with accessType=Write from E7 to E18
R22. Access with accessType=ReadWrite from E7 to E25
R23. Triggering from E7 to E4
R24. Composition from E7 to E7
R25. Composition from E5 to E5
R26. Line from E9 to E8
R27. Realization from E8 to E5
R28. Serving from E8 to E7
R29. Assignment from E11 to E7
R30. Association from E11 to E17
