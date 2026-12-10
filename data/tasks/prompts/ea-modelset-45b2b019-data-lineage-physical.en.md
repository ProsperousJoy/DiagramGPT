Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 18 elements and 18 relationships.
Title: Data lineage physical

Elements:
E1. DataObject "Application Physical Model"
E2. DataObject "DBMS Specific Enterprise Physical Model"
E3. DataObject "Analytical Physical Model"
E4. DataObject "Datamart Physical Model"
E5. Artifact "Appl DB"
E6. SystemSoftware "ETL"
E7. Artifact "EDB/ODB"
E8. SystemSoftware "ETL"
E9. Artifact "EDW"
E10. SystemSoftware "ETL"
E11. Artifact "DM"
E12. SystemSoftware "ETL"
E13. Artifact "Interim store"
E14. SystemSoftware "ETL"
E15. SystemSoftware "ETL"
E16. Artifact "Interim store"
E17. SystemSoftware "ETL"
E18. Label "Creating lineage from source systems to analytical layer is a daunting task and very difficult to keep current"

Relationships:
R1. Access with accessType=Read from E12 to E5
R2. Access with accessType=Write from E12 to E13
R3. Access with accessType=Read from E14 to E13
R4. Access with accessType=Write from E14 to E7
R5. Access with accessType=Read from E10 to E9
R6. Access with accessType=Write from E10 to E11
R7. Access with accessType=Read from E8 to E7
R8. Access with accessType=Write from E8 to E9
R9. Association from E5 to E1
R10. Association from E7 to E2
R11. Association from E9 to E3
R12. Association from E11 to E4
R13. Access with accessType=Write from E15 to E16
R14. Access with accessType=Read from E15 to E7
R15. Access with accessType=Read from E17 to E16
R16. Access with accessType=Write from E17 to E9
R17. Access with accessType=Write from E6 to E5
R18. Access with accessType=Write from E6 to E7
