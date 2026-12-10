Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 66 elemen dan 43 hubungan.
Judul: Workplan

Elemen:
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
E24. ApplicationComponent "MS Power BI" (di dalam E22)
E25. ApplicationComponent "SharePoint Information Architecture" (di dalam E23)
E26. ApplicationComponent "SharePoint Audit Logs" (di dalam E23)
E27. DataObject "ModelMate PowerApp Definition"
E28. ApplicationComponent "PowerApps Server Web Host"
E29. ApplicationComponent "ASP/NET MVC Web App"
E30. ApplicationComponent "MAP Toolkit" (di dalam E23)
E31. ApplicationComponent "Neo4j Browser" (di dalam E22)
E32. ApplicationService "ModelMate Entity Manager"
E33. ApplicationFunction "ModelMate API Testing"
E34. ApplicationComponent ".NET Application Architecture" (di dalam E23)
E35. ApplicationComponent "Perfmon & .NET Profiler" (di dalam E23)
E36. ApplicationComponent "Linkurious Graph Visulization" (di dalam E22)
E37. ApplicationFunction "PowerApps Designer"
E38. ApplicationFunction "Access to Local SQL Databases"
E39. Container "Entity Framework 6.1"
E40. DataObject "PSN ModelMate Lib C# Classes"
E41. DataObject "PSN ModelMate Lib C# Classes"
E42. ApplicationComponent "ModelMate Library"
E43. ApplicationComponent "ModelMate Test Console Application"
E44. ApplicationComponent "SAP Configuration Manager" (di dalam E23)
E45. ApplicationComponent "R" (di dalam E22)
E46. ApplicationComponent "PowerApps Studio"
E47. ApplicationComponent "PowerApps Gateway"
E48. ApplicationComponent "SQL Server DDL" (di dalam E23)
E49. ApplicationComponent "Splunk" (di dalam E22)
E50. DataObject "ModelMate SQL Server Repository"
E51. ApplicationInterface "Database Query & Management UI"
E52. DataObject "ModelMate Entity Model"
E53. DataObject "PSN ModelMate EDMX Model & C# Classes"
E54. DataObject "ModelMate Test Program.cs"
E55. ApplicationComponent "Azure Resource Manager/Resource Groups" (di dalam E23)
E56. ApplicationComponent "Azure OMS" (di dalam E23)
E57. ApplicationFunction "Database First: Create EDM Model"
E58. ApplicationFunction "Edit-Build-Debug"
E59. ApplicationInterface "Editing"
E60. DataObject "ModelMate XSD Schema"
E61. ApplicationFunction "Create SQL Database Schema & Databases"
E62. ApplicationComponent "AWS" (di dalam E23)
E63. ApplicationComponent "XSD2DB"
E64. ApplicationComponent "SQL Server Management Studio"
E65. ApplicationComponent "Visual Studio 2015"
E66. ApplicationInterface "Debugging"

Hubungan:
R1. Access dengan accessType=Write dari E61 ke E60
R2. Serving dari E63 ke E61
R3. Serving dari E65 ke E57
R4. Serving dari E65 ke E58
R5. Access dengan accessType=Write dari E57 ke E52
R6. Serving dari E42 ke E32
R7. Serving dari E42 ke E29
R8. Association dari E52 ke E42
R9. Association dari E53 ke E52
R10. Serving dari E20 ke E43
R11. Serving dari E20 ke E15
R12. Serving dari E20 ke E14
R13. Serving dari E20 ke E13
R14. Serving dari E33 ke E21
R15. Serving dari E43 ke E33
R16. Association dari E54 ke E43
R17. Serving dari E64 ke E51
R18. Serving dari E32 ke E20
R19. Access dengan accessType=Write dari E58 ke E52
R20. Access dengan accessType=Write dari E58 ke E53
R21. Access dengan accessType=Write dari E58 ke E54
R22. Serving dari E58 ke E59
R23. Serving dari E58 ke E66
R24. Association dari E16 ke E9
R25. Access dengan accessType=Write dari E16 ke E27
R26. Serving dari E46 ke E37
R27. Access dengan accessType=Write dari E37 ke E27
R28. Serving dari E47 ke E38
R29. Serving dari E38 ke E16
R30. Serving dari E38 ke E17
R31. Serving dari E38 ke E37
R32. Serving dari E38 ke E19
R33. Serving dari E38 ke E28
R34. Access dengan accessType=Write dari E17 ke E27
R35. Association dari E17 ke E10
R36. Access dengan accessType=Write dari E19 ke E27
R37. Association dari E19 ke E11
R38. Association dari E18 ke E12
R39. Access dengan accessType=Write dari E28 ke E27
R40. Serving dari E28 ke E18
R41. Serving dari E29 ke E18
R42. Association dari E40 ke E42
R43. Access dengan accessType=Write dari E45 ke E50
