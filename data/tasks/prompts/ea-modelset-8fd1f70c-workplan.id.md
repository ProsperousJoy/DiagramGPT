Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 28 elemen dan 32 hubungan.
Judul: Workplan

Elemen:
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

Hubungan:
R1. Access dengan accessType=Write dari E21 ke E20
R2. Serving dari E25 ke E21
R3. Serving dari E28 ke E17
R4. Serving dari E28 ke E18
R5. Access dengan accessType=Write dari E17 ke E14
R6. Serving dari E10 ke E11
R7. Serving dari E10 ke E7
R8. Association dari E14 ke E10
R9. Association dari E15 ke E11
R10. Serving dari E11 ke E8
R11. Serving dari E5 ke E12
R12. Serving dari E5 ke E4
R13. Serving dari E5 ke E3
R14. Serving dari E5 ke E2
R15. Serving dari E9 ke E6
R16. Serving dari E12 ke E9
R17. Association dari E16 ke E12
R18. Serving dari E27 ke E23
R19. Serving dari E22 ke E21
R20. Access dengan accessType=Write dari E22 ke E13
R21. Serving dari E22 ke E17
R22. Serving dari E22 ke E10
R23. Serving dari E22 ke E27
R24. Serving dari E22 ke E1
R25. Serving dari E7 ke E5
R26. Serving dari E8 ke E5
R27. Access dengan accessType=Write dari E18 ke E14
R28. Access dengan accessType=Write dari E18 ke E15
R29. Access dengan accessType=Write dari E18 ke E16
R30. Serving dari E18 ke E19
R31. Serving dari E18 ke E24
R32. Serving dari E26 ke E22
