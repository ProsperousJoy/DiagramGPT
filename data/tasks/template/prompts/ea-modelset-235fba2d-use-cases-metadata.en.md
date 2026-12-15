Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 25 elements and 24 relationships.
Title: Use Cases: metadata

Elements:
E1. BusinessFunction "Create Schema"
E2. BusinessRole "metadata.insert.schema"
E3. BusinessFunction "Update Entity Info"
E4. BusinessRole "metadata.update.entityInfo"
E5. BusinessFunction "Create Metadata"
E6. BusinessRole "metadata.insert"
E7. BusinessFunction "Update Schema Status"
E8. BusinessRole "metadata.update.schemaStatus"
E9. BusinessFunction "Delete Default Vesrion"
E10. BusinessRole "metadata.delete.defaultVersion"
E11. BusinessActor "Authenticated User"
E12. BusinessFunction "Update Default Version"
E13. BusinessRole "metadata.update.defaultVersion"
E14. BusinessFunction "Delete Entity"
E15. BusinessRole "metadata.delete.entity"
E16. BusinessFunction "Get Entity Dependencies"
E17. BusinessRole "metadata.find.dependencies"
E18. BusinessFunction "Get Entity Roles"
E19. BusinessRole "metadata.find.roles"
E20. BusinessFunction "Get Entity Names"
E21. BusinessRole "metadata.find.entityNames"
E22. BusinessFunction "Get Metadata"
E23. BusinessRole "metadata.find.entityMetadata"
E24. BusinessFunction "Get Entity Versions"
E25. BusinessRole "metadata.find.entityVersions"

Relationships:
R1. Serving from E5 to E6
R2. Serving from E1 to E2
R3. Serving from E7 to E8
R4. Serving from E9 to E10
R5. Serving from E3 to E4
R6. Serving from E12 to E13
R7. Serving from E14 to E15
R8. Assignment from E11 to E21
R9. Assignment from E11 to E2
R10. Assignment from E11 to E15
R11. Assignment from E11 to E6
R12. Assignment from E11 to E4
R13. Assignment from E11 to E25
R14. Assignment from E11 to E8
R15. Assignment from E11 to E23
R16. Assignment from E11 to E19
R17. Assignment from E11 to E10
R18. Assignment from E11 to E13
R19. Assignment from E11 to E17
R20. Serving from E16 to E17
R21. Serving from E18 to E19
R22. Serving from E20 to E21
R23. Serving from E22 to E23
R24. Serving from E24 to E25
