Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 66 elements and 43 relationships.
Title: Workplan

Elements:
E1. Principle "Laverage MS Platform (development/SQL/EF/BI)"
E2. Principle "Laverage Archi as Modeling & Template Design Tool"
E3. Principle "Leverage ArchiMate EFF (serialization/data model)"
E4. Principle "Leverage Simplicity of Template Processing"
E5. Principle "Leverage Simplicity of Pipeline Processing"
E6. Principle "Leverage EA/ArchiMate Experience"
E7. Principle "Leverage 3D Experience"
E8. Principle "Leverage XSD2DB"
E9. ApplicationInterface "PC UI"
E10. ApplicationInterface "Tablet UI"
E11. ApplicationInterface "SmartPhone UI"
E12. ApplicationInterface "Web UI"
E13. ApplicationComponent "ModelMate PowerShell Cmdlets"
E14. ApplicationComponent "ModelMate REST API (OData)"
E15. ApplicationComponent "ModelMate HoloLens Application"
E16. ApplicationComponent "PowerApps Studio Windows Host"
E17. ApplicationComponent "PowerApps Tablet Host (Android, iOS)"
E18. ApplicationComponent "Web Browser"
E19. ApplicationComponent "PowerApps Smartphone Host (Android, iOS)"
E20. ApplicationInterface "ModelMate API"
E21. ApplicationInterface "ModelMate Test Console Application UI"
E22. Container "Analysis"
E23. Container "ModelMate Data Sources"
E24. ApplicationComponent "MS Power BI" (inside E22)
E25. ApplicationComponent "SharePoint Information Architecture" (inside E23)
E26. ApplicationComponent "SharePoint Audit Logs" (inside E23)
E27. DataObject "ModelMate PowerApp Definition"
E28. ApplicationComponent "PowerApps Server Web Host"
E29. ApplicationComponent "ASP/NET MVC Web App"
E30. ApplicationComponent "MAP Toolkit" (inside E23)
E31. ApplicationComponent "Neo4j Browser" (inside E22)
E32. ApplicationService "ModelMate Entity Manager"
E33. ApplicationFunction "ModelMate API Testing"
E34. ApplicationComponent ".NET Application Architecture" (inside E23)
E35. ApplicationComponent "Perfmon & .NET Profiler" (inside E23)
E36. ApplicationComponent "Linkurious Graph Visulization" (inside E22)
E37. ApplicationFunction "PowerApps Designer"
E38. ApplicationFunction "Access to Local SQL Databases"
E39. Container "Entity Framework 6.1"
E40. DataObject "PSN ModelMate Lib C# Classes"
E41. DataObject "PSN ModelMate Lib C# Classes"
E42. ApplicationComponent "ModelMate Library"
E43. ApplicationComponent "ModelMate Test Console Application"
E44. ApplicationComponent "SAP Configuration Manager" (inside E23)
E45. ApplicationComponent "R" (inside E22)
E46. ApplicationComponent "PowerApps Studio"
E47. ApplicationComponent "PowerApps Gateway"
E48. ApplicationComponent "SQL Server DDL" (inside E23)
E49. ApplicationComponent "Splunk" (inside E22)
E50. DataObject "ModelMate SQL Server Repository"
E51. ApplicationInterface "Database Query & Management UI"
E52. DataObject "ModelMate Entity Model"
E53. DataObject "PSN ModelMate EDMX Model & C# Classes"
E54. DataObject "ModelMate Test Program.cs"
E55. ApplicationComponent "Azure Resource Manager/Resource Groups" (inside E23)
E56. ApplicationComponent "Azure OMS" (inside E23)
E57. ApplicationFunction "Database First: Create EDM Model"
E58. ApplicationFunction "Edit-Build-Debug"
E59. ApplicationInterface "Editing"
E60. DataObject "ModelMate XSD Schema"
E61. ApplicationFunction "Create SQL Database Schema & Databases"
E62. ApplicationComponent "AWS" (inside E23)
E63. ApplicationComponent "XSD2DB"
E64. ApplicationComponent "SQL Server Management Studio"
E65. ApplicationComponent "Visual Studio 2015"
E66. ApplicationInterface "Debugging"

Relationships:
R1. Access with accessType=Write from E61 to E60
R2. Serving from E63 to E61
R3. Serving from E65 to E57
R4. Serving from E65 to E58
R5. Access with accessType=Write from E57 to E52
R6. Serving from E42 to E32
R7. Serving from E42 to E29
R8. Association from E52 to E42
R9. Association from E53 to E52
R10. Serving from E20 to E43
R11. Serving from E20 to E15
R12. Serving from E20 to E14
R13. Serving from E20 to E13
R14. Serving from E33 to E21
R15. Serving from E43 to E33
R16. Association from E54 to E43
R17. Serving from E64 to E51
R18. Serving from E32 to E20
R19. Access with accessType=Write from E58 to E52
R20. Access with accessType=Write from E58 to E53
R21. Access with accessType=Write from E58 to E54
R22. Serving from E58 to E59
R23. Serving from E58 to E66
R24. Association from E16 to E9
R25. Access with accessType=Write from E16 to E27
R26. Serving from E46 to E37
R27. Access with accessType=Write from E37 to E27
R28. Serving from E47 to E38
R29. Serving from E38 to E16
R30. Serving from E38 to E17
R31. Serving from E38 to E37
R32. Serving from E38 to E19
R33. Serving from E38 to E28
R34. Access with accessType=Write from E17 to E27
R35. Association from E17 to E10
R36. Access with accessType=Write from E19 to E27
R37. Association from E19 to E11
R38. Association from E18 to E12
R39. Access with accessType=Write from E28 to E27
R40. Serving from E28 to E18
R41. Serving from E29 to E18
R42. Association from E40 to E42
R43. Access with accessType=Write from E45 to E50
