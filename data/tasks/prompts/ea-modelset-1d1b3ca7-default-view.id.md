Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 70 elemen dan 76 hubungan.
Judul: Default View

Elemen:
E1. BusinessRole "All Users"
E2. BusinessRole "Create Purchase" (di dalam E1)
E3. BusinessRole "Create Approval" (di dalam E1)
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
E17. BusinessProcess "Assign roles" (di dalam E12)
E18. BusinessProcess "Create Model" (di dalam E13)
E19. BusinessProcess "Change Model" (di dalam E13)
E20. BusinessProcess "Export as owl" (di dalam E13)
E21. BusinessProcess "Registration" (di dalam E14)
E22. BusinessProcess "Login" (di dalam E14)
E23. BusinessProcess "Rate/Comment" (di dalam E15)
E24. BusinessProcess "Buy" (di dalam E15)
E25. BusinessProcess "Upload" (di dalam E16)
E26. BusinessProcess "Approve" (di dalam E16)
E27. BusinessProcess "Configure Process" (di dalam E16)
E28. BusinessProcess "Execute Process" (di dalam E16)
E29. ApplicationComponent "GUI"
E30. ApplicationService "External Application Communication"
E31. ApplicationService "Authentication" (di dalam E29)
E32. ApplicationService "Parse and Import processes" (di dalam E29)
E33. ApplicationService "Rate, Buy Process" (di dalam E29)
E34. ApplicationService "Approve, Configure and Execute Processes" (di dalam E29)
E35. ApplicationService "ProcessModelling Service" (di dalam E29)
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
E49. ApplicationComponent "Event Logger" (di dalam E44)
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

Hubungan:
R1. Triggering dari E6 ke E1
R2. Triggering dari E7 ke E2
R3. Assignment dari E70 ke E69
R4. Assignment dari E70 ke E67
R5. Assignment dari E69 ke E63
R6. Assignment dari E69 ke E66
R7. Assignment dari E69 ke E65
R8. Assignment dari E69 ke E68
R9. Assignment dari E69 ke E62
R10. Realization dari E63 ke E61
R11. Realization dari E66 ke E55
R12. Assignment dari E36 ke E38
R13. Realization dari E65 ke E59
R14. Realization dari E67 ke E64
R15. Association dari E64 ke E45
R16. Association dari E64 ke E53
R17. Association dari E64 ke E57
R18. Association dari E64 ke E44
R19. Association dari E64 ke E46
R20. Association dari E64 ke E40
R21. Association dari E64 ke E42
R22. Serving dari E64 ke E29
R23. Access dengan accessType=Write dari E45 ke E51
R24. Assignment dari E45 ke E54
R25. Assignment dari E45 ke E48
R26. Access dengan accessType=Write dari E45 ke E41
R27. Serving dari E46 ke E60
R28. Realization dari E46 ke E35
R29. Triggering dari E4 ke E1
R30. Realization dari E23 ke E4
R31. Realization dari E24 ke E7
R32. Realization dari E13 ke E11
R33. Realization dari E17 ke E5
R34. Triggering dari E8 ke E1
R35. Access dengan accessType=Write dari E39 ke E41
R36. Assignment dari E40 ke E39
R37. Assignment dari E42 ke E43
R38. Serving dari E29 ke E54
R39. Serving dari E31 ke E14
R40. Serving dari E32 ke E25
R41. Serving dari E33 ke E15
R42. Serving dari E34 ke E16
R43. Serving dari E35 ke E13
R44. Assignment dari E53 ke E52
R45. Access dengan accessType=Write dari E60 ke E59
R46. Realization dari E48 ke E31
R47. Access dengan accessType=Write dari E48 ke E47
R48. Assignment dari E57 ke E56
R49. Assignment dari E44 ke E50
R50. Assignment dari E49 ke E37
R51. Access dengan accessType=Write dari E52 ke E51
R52. Access dengan accessType=Write dari E52 ke E58
R53. Realization dari E52 ke E33
R54. Access dengan accessType=Write dari E37 ke E61
R55. Access dengan accessType=Write dari E43 ke E51
R56. Access dengan accessType=Write dari E38 ke E51
R57. Access dengan accessType=Write dari E38 ke E59
R58. Realization dari E38 ke E30
R59. Access dengan accessType=Write dari E38 ke E55
R60. Realization dari E56 ke E32
R61. Access dengan accessType=Write dari E56 ke E51
R62. Access dengan accessType=Write dari E56 ke E59
R63. Access dengan accessType=Write dari E50 ke E59
R64. Access dengan accessType=Write dari E50 ke E51
R65. Realization dari E50 ke E34
R66. Access dengan accessType=Write dari E54 ke E51
R67. Realization dari E14 ke E6
R68. Realization dari E16 ke E10
R69. Realization dari E26 ke E9
R70. Realization dari E25 ke E8
R71. Triggering dari E5 ke E1
R72. Triggering dari E10 ke E1
R73. Triggering dari E11 ke E1
R74. Realization dari E68 ke E47
R75. Realization dari E62 ke E58
R76. Triggering dari E9 ke E3
