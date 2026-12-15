Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 25 elemen dan 24 hubungan.
Judul: Use Cases: metadata

Elemen:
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

Hubungan:
R1. Serving dari E5 ke E6
R2. Serving dari E1 ke E2
R3. Serving dari E7 ke E8
R4. Serving dari E9 ke E10
R5. Serving dari E3 ke E4
R6. Serving dari E12 ke E13
R7. Serving dari E14 ke E15
R8. Assignment dari E11 ke E21
R9. Assignment dari E11 ke E2
R10. Assignment dari E11 ke E15
R11. Assignment dari E11 ke E6
R12. Assignment dari E11 ke E4
R13. Assignment dari E11 ke E25
R14. Assignment dari E11 ke E8
R15. Assignment dari E11 ke E23
R16. Assignment dari E11 ke E19
R17. Assignment dari E11 ke E10
R18. Assignment dari E11 ke E13
R19. Assignment dari E11 ke E17
R20. Serving dari E16 ke E17
R21. Serving dari E18 ke E19
R22. Serving dari E20 ke E21
R23. Serving dari E22 ke E23
R24. Serving dari E24 ke E25
