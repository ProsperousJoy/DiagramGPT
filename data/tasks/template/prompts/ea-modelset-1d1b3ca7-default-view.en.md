Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 70 elements and 76 relationships.
Title: Default View

Elements:
E1. BusinessRole "All Users"
E2. BusinessRole "Create Purchase" (inside E1)
E3. BusinessRole "Create Approval" (inside E1)
E4. BusinessService "Comment/Rate Models"
E5. BusinessService "Assign Roles"
E6. BusinessService "Authentification"
E7. BusinessService "Buy Process"
E8. BusinessService "Upload Process"
E9. BusinessService "Approve"
E10. BusinessService "Manage Process"
E11. BusinessService "Process Modelling/Editing/Exporting"
E12. BusinessProcess "Management Portal"
E13. BusinessProcess "S-BPMN Modellierung"
E14. BusinessProcess "Authentification"
E15. BusinessProcess "Market Place"
E16. BusinessProcess "Manage Process"
E17. BusinessProcess "Assign roles" (inside E12)
E18. BusinessProcess "Create Model" (inside E13)
E19. BusinessProcess "Change Model" (inside E13)
E20. BusinessProcess "Export as owl" (inside E13)
E21. BusinessProcess "Registration" (inside E14)
E22. BusinessProcess "Login" (inside E14)
E23. BusinessProcess "Rate/Comment" (inside E15)
E24. BusinessProcess "Buy" (inside E15)
E25. BusinessProcess "Upload" (inside E16)
E26. BusinessProcess "Approve" (inside E16)
E27. BusinessProcess "Configure Process" (inside E16)
E28. BusinessProcess "Execute Process" (inside E16)
E29. ApplicationComponent "GUI"
E30. ApplicationService "External Application Communication"
E31. ApplicationService "Authentication" (inside E29)
E32. ApplicationService "Parse and Import processes" (inside E29)
E33. ApplicationService "Rate, Buy Process" (inside E29)
E34. ApplicationService "Approve, Configure and Execute Processes" (inside E29)
E35. ApplicationService "ProcessModelling Service" (inside E29)
E36. ApplicationComponent "External Communicator"
E37. ApplicationFunction "Log Events"
E38. ApplicationFunction "Receive/Get external Data"
E39. ApplicationFunction "Distribute Configuration Data"
E40. ApplicationComponent "Configuration Service"
E41. DataObject "Configuration Data"
E42. ApplicationComponent "Service Discovery"
E43. ApplicationFunction "Save Service Discovery Data"
E44. ApplicationComponent "ProcessEngine"
E45. ApplicationComponent "Administrative (Gateway)"
E46. ApplicationComponent "Modelling Platform"
E47. DataObject "Administration Data"
E48. ApplicationFunction "Authentification Service"
E49. ApplicationComponent "Event Logger" (inside E44)
E50. ApplicationFunction "Execute Process"
E51. DataObject "Service Discovery Data"
E52. ApplicationFunction "Rate, Buy, Sell, Approve Processes"
E53. ApplicationComponent "Process Store"
E54. ApplicationFunction "Forwarding"
E55. DataObject "External Data"
E56. ApplicationFunction "Save Process"
E57. ApplicationComponent "ProcessModelStorage"
E58. DataObject "Process Store Data"
E59. DataObject "Process Model Storage"
E60. ApplicationFunction "Process Modelling"
E61. DataObject "Workflow Execution Data"
E62. Artifact "ippr_store"
E63. Artifact "ippr_event_logger"
E64. TechnologyService "Application Hosting"
E65. Artifact "ippr"
E66. Artifact "ippr_communicator"
E67. SystemSoftware "Application Server"
E68. Artifact "ippr_security"
E69. SystemSoftware "Database Server"
E70. Device "PC"

Relationships:
R1. Triggering from E6 to E1
R2. Triggering from E7 to E2
R3. Assignment from E70 to E69
R4. Assignment from E70 to E67
R5. Assignment from E69 to E63
R6. Assignment from E69 to E66
R7. Assignment from E69 to E65
R8. Assignment from E69 to E68
R9. Assignment from E69 to E62
R10. Realization from E63 to E61
R11. Realization from E66 to E55
R12. Assignment from E36 to E38
R13. Realization from E65 to E59
R14. Realization from E67 to E64
R15. Association from E64 to E45
R16. Association from E64 to E53
R17. Association from E64 to E57
R18. Association from E64 to E44
R19. Association from E64 to E46
R20. Association from E64 to E40
R21. Association from E64 to E42
R22. Serving from E64 to E29
R23. Access with accessType=Write from E45 to E51
R24. Assignment from E45 to E54
R25. Assignment from E45 to E48
R26. Access with accessType=Write from E45 to E41
R27. Serving from E46 to E60
R28. Realization from E46 to E35
R29. Triggering from E4 to E1
R30. Realization from E23 to E4
R31. Realization from E24 to E7
R32. Realization from E13 to E11
R33. Realization from E17 to E5
R34. Triggering from E8 to E1
R35. Access with accessType=Write from E39 to E41
R36. Assignment from E40 to E39
R37. Assignment from E42 to E43
R38. Serving from E29 to E54
R39. Serving from E31 to E14
R40. Serving from E32 to E25
R41. Serving from E33 to E15
R42. Serving from E34 to E16
R43. Serving from E35 to E13
R44. Assignment from E53 to E52
R45. Access with accessType=Write from E60 to E59
R46. Realization from E48 to E31
R47. Access with accessType=Write from E48 to E47
R48. Assignment from E57 to E56
R49. Assignment from E44 to E50
R50. Assignment from E49 to E37
R51. Access with accessType=Write from E52 to E51
R52. Access with accessType=Write from E52 to E58
R53. Realization from E52 to E33
R54. Access with accessType=Write from E37 to E61
R55. Access with accessType=Write from E43 to E51
R56. Access with accessType=Write from E38 to E51
R57. Access with accessType=Write from E38 to E59
R58. Realization from E38 to E30
R59. Access with accessType=Write from E38 to E55
R60. Realization from E56 to E32
R61. Access with accessType=Write from E56 to E51
R62. Access with accessType=Write from E56 to E59
R63. Access with accessType=Write from E50 to E59
R64. Access with accessType=Write from E50 to E51
R65. Realization from E50 to E34
R66. Access with accessType=Write from E54 to E51
R67. Realization from E14 to E6
R68. Realization from E16 to E10
R69. Realization from E26 to E9
R70. Realization from E25 to E8
R71. Triggering from E5 to E1
R72. Triggering from E10 to E1
R73. Triggering from E11 to E1
R74. Realization from E68 to E47
R75. Realization from E62 to E58
R76. Triggering from E9 to E3
