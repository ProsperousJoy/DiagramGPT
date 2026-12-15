Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 26 elements and 25 relationships.
Title: Data lineage physical (copy)

Elements:
E1. BusinessObject "Conceptual Model"
E2. SystemSoftware "System Software"
E3. SystemSoftware "System Software"
E4. TechnologyCollaboration "Technology Collaboration"
E5. DataObject "Enterprise Logical Model"
E6. DataObject "Analytical Logical Model"
E7. DataObject "Application Logical Model"
E8. DataObject "Analytical Physical Model"
E9. DataObject "Application Physical Model"
E10. DataObject "DBMS Specific Enterprise Physical Model"
E11. DataObject "Datamart Physical Model"
E12. TechnologyProcess "integration technology"
E13. Artifact "Appl DB"
E14. SystemSoftware "ETL"
E15. Artifact "EDB/ODB"
E16. SystemSoftware "ETL"
E17. Artifact "EDW"
E18. SystemSoftware "ETL"
E19. Artifact "DM"
E20. SystemSoftware "ETL"
E21. Artifact "Interim store"
E22. SystemSoftware "ETL"
E23. SystemSoftware "ETL"
E24. Artifact "Interim store"
E25. SystemSoftware "ETL"
E26. Label "Creating lineage from source systems to analytical layer is a daunting task and very difficult to keep current. tooling"

Relationships:
R1. Association from E10 to E5 "derived lineage"
R2. Association from E9 to E5 "lineage"
R3. Association from E8 to E6 "Transformed into"
R4. Access with accessType=Read from E20 to E13
R5. Access with accessType=Write from E20 to E21
R6. Access with accessType=Read from E22 to E21
R7. Access with accessType=Write from E22 to E15
R8. Access with accessType=Read from E18 to E17
R9. Access with accessType=Write from E18 to E19
R10. Access with accessType=Read from E16 to E15
R11. Access with accessType=Write from E16 to E17
R12. Association from E13 to E9
R13. Association from E15 to E10
R14. Association from E17 to E8
R15. Association from E19 to E11
R16. Access with accessType=Write from E23 to E24
R17. Access with accessType=Read from E23 to E15
R18. Access with accessType=Read from E25 to E24
R19. Access with accessType=Write from E25 to E17
R20. Access with accessType=Write from E14 to E13
R21. Access with accessType=Write from E14 to E15
R22. Realization from E7 to E1 "derive"
R23. Association from E7 to E5 "lineage"
R24. Realization from E5 to E1 "Transformed from"
R25. Association from E5 to E6 "lineage"
