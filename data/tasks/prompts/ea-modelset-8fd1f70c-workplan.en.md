Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 28 elements and 32 relationships.
Title: Workplan

Elements:
E1. ApplicationComponent "PowerApps"
E2. ApplicationComponent "ModelMate PowerShell Cmdlets"
E3. ApplicationComponent "ModelMate REST API (OData)"
E4. ApplicationComponent "ModelMate HoloLens"
E5. ApplicationInterface "ModelMate API"
E6. ApplicationInterface "ModelMate Test Console Application"
E7. ApplicationService "Low Level Entity Management"
E8. ApplicationService "High Level Entity Management"
E9. ApplicationFunction "ModelMate API Testing"
E10. ApplicationComponent "ModelMateModel DAL"
E11. ApplicationComponent "ModelMateLib"
E12. ApplicationComponent "ModelMate Test Console Application"
E13. DataObject "ModelMate SQL Server Repository"
E14. DataObject "ModelMateModel C# Classes"
E15. DataObject "ModelMateLib C# Classes"
E16. DataObject "ModelMate Test Program.cs"
E17. ApplicationFunction "Database First: Create Code Classes"
E18. ApplicationFunction "Edit-Build-Debug"
E19. ApplicationInterface "Editing"
E20. DataObject "ModelMate XSD Schema"
E21. ApplicationFunction "Create SQL Database Schema & Databases"
E22. ApplicationFunction "Database Engine"
E23. ApplicationInterface "Database Query & Management"
E24. ApplicationInterface "Debugging"
E25. ApplicationComponent "xsd2db.exe"
E26. ApplicationComponent "SQL Server"
E27. ApplicationComponent "SQL Server Management Studio"
E28. ApplicationComponent "Visual Studio 2015"

Relationships:
R1. Access with accessType=Write from E21 to E20
R2. Serving from E25 to E21
R3. Serving from E28 to E17
R4. Serving from E28 to E18
R5. Access with accessType=Write from E17 to E14
R6. Serving from E10 to E11
R7. Serving from E10 to E7
R8. Association from E14 to E10
R9. Association from E15 to E11
R10. Serving from E11 to E8
R11. Serving from E5 to E12
R12. Serving from E5 to E4
R13. Serving from E5 to E3
R14. Serving from E5 to E2
R15. Serving from E9 to E6
R16. Serving from E12 to E9
R17. Association from E16 to E12
R18. Serving from E27 to E23
R19. Serving from E22 to E21
R20. Access with accessType=Write from E22 to E13
R21. Serving from E22 to E17
R22. Serving from E22 to E10
R23. Serving from E22 to E27
R24. Serving from E22 to E1
R25. Serving from E7 to E5
R26. Serving from E8 to E5
R27. Access with accessType=Write from E18 to E14
R28. Access with accessType=Write from E18 to E15
R29. Access with accessType=Write from E18 to E16
R30. Serving from E18 to E19
R31. Serving from E18 to E24
R32. Serving from E26 to E22
