Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 78 elemen dan 69 hubungan.
Judul: Technical view - infrastructure

Elemen:
E1. Container "Semantic Functional content"
E2. Container "Technical Application Functional content"
E3. Representation "Representation" (di dalam E1)
E4. ApplicationService "Digital Solution Service" (di dalam E2)
E5. DataObject "Data" (di dalam E3)
E6. ApplicationComponent "Digital Solution Component" (di dalam E2)
E7. Grouping "Technology Infrastructure Functional content"
E8. Location "Outsourcing"
E9. TechnologyService "Computing Hosting, Networking, and Data Hosting Infrastructure" (di dalam E7)
E10. Container "Organisational view"
E11. TechnologyService "Application Service" (di dalam E9)
E12. TechnologyService "Saas" (di dalam E8)
E13. TechnologyService "Data Access Service" (di dalam E9)
E14. TechnologyService "Intranet Service" (di dalam E9)
E15. TechnologyService "Remote Desktop Service" (di dalam E9)
E16. TechnologyService "VPN Service" (di dalam E9)
E17. TechnologyService "Web Service" (di dalam E9)
E18. TechnologyService "PaaS" (di dalam E12)
E19. BusinessRole "Digital Public Service Delivery Consumer" (di dalam E10)
E20. BusinessRole "Digital Public Service Delivery Provider" (di dalam E10)
E21. Contract "Specific Agreement" (di dalam E10)
E22. TechnologyService "IaaS" (di dalam E18)
E23. Location "On Premise Facility"
E24. TechnologyInterface "Application Interface" (di dalam E23)
E25. TechnologyInterface "Data Interface" (di dalam E23)
E26. TechnologyInterface "Intranetwork Service" (di dalam E23)
E27. TechnologyInterface "Remote Desktop Interface" (di dalam E23)
E28. TechnologyInterface "Terminal Interface" (di dalam E23)
E29. TechnologyInterface "VPN Interface" (di dalam E23)
E30. TechnologyInterface "Internet Interface" (di dalam E23)
E31. Grouping "Technology Infrastructure Governance content"
E32. Container "Legal view"
E33. Contract "Technical Agreement" (di dalam E31)
E34. BusinessObject "Shared Legal Framework" (di dalam E32)
E35. Grouping "Server, Storage, Virtualization" (di dalam E23)
E36. Node "Data Server" (di dalam E35)
E37. Node "Intranet Server" (di dalam E35)
E38. Node "Remote Desktop Services Server" (di dalam E35)
E39. Node "Virtual Private Network Server" (di dalam E35)
E40. Node "Web Server" (di dalam E35)
E41. Node "Application Server" (di dalam E35)
E42. Artifact "Data Space" (di dalam E36)
E43. SystemSoftware "Host Data Management" (di dalam E36)
E44. Artifact "Internal Website" (di dalam E37)
E45. SystemSoftware "VPN Application" (di dalam E39)
E46. Artifact "External Website" (di dalam E40)
E47. Node "Front-end Firewall" (di dalam E40)
E48. SystemSoftware "Data Virtualization" (di dalam E36)
E49. SystemSoftware "Host Application" (di dalam E41)
E50. Contract "Technical Interoperability Agreement" (di dalam E31)
E51. Principle "Architecture Principle"
E52. SystemSoftware "VPN Server Environment" (di dalam E39)
E53. Artifact "Data Warehouse" (di dalam E36)
E54. Artifact "Internal Web Application Database" (di dalam E37)
E55. Artifact "External Web Application Database" (di dalam E40)
E56. SystemSoftware "Application Server Software Environment" (di dalam E41)
E57. SystemSoftware "Data Server Software Environment" (di dalam E36)
E58. Requirement "Detail-Level Architecture Requirement"
E59. Artifact "Data Lake" (di dalam E36)
E60. SystemSoftware "Intranet Application" (di dalam E37)
E61. SystemSoftware "Web Application" (di dalam E40)
E62. Node "High Performance Server" (di dalam E35)
E63. Artifact "Data Hub" (di dalam E36)
E64. DataObject "Solution Specification"
E65. SystemSoftware "Intranet Server Environment" (di dalam E37)
E66. SystemSoftware "Web Server Environment" (di dalam E40)
E67. Artifact "Triplestore" (di dalam E36)
E68. Meaning "Knowledge" (di dalam E67)
E69. Node "Back-end Firewall" (di dalam E23)
E70. Device "User Terminal" (di dalam E23)
E71. Node "Extranet Firewall" (di dalam E23)
E72. CommunicationNetwork "Enterprise Service Bus" (di dalam E23)
E73. Device "Sensor"
E74. CommunicationNetwork "Internet"
E75. Path "VPN Path" (di dalam E74)
E76. Device "Smart Device"
E77. Device "VPN Client Device"
E78. SystemSoftware "VPN Client" (di dalam E77)

Hubungan:
R1. Influence dari E34 ke E7
R2. Influence dari E34 ke E31
R3. Realization dari E6 ke E4
R4. Access dengan accessType=Write dari E4 ke E5
R5. Association dari E19 ke E33
R6. Association dari E20 ke E33
R7. Composition dari E21 ke E33
R8. Influence dari E51 ke E58
R9. Influence dari E51 ke E7
R10. Influence dari E51 ke E31
R11. Association dari E58 ke E7 "Adds granularity"
R12. Association dari E58 ke E31 "Adds granularity"
R13. Realization dari E64 ke E58
R14. Flow dari E9 ke E72
R15. Serving dari E9 ke E6
R16. Access dengan accessType=Write dari E13 ke E42
R17. Access dengan accessType=Write dari E14 ke E44
R18. Access dengan accessType=Write dari E17 ke E46
R19. Association dari E76 ke E74
R20. Association dari E73 ke E74
R21. Realization dari E12 ke E4
R22. Serving dari E18 ke E9
R23. Serving dari E22 ke E35
R24. Composition dari E70 ke E28
R25. Association dari E54 ke E44
R26. Serving dari E65 ke E60
R27. Composition dari E60 ke E26
R28. Realization dari E60 ke E14
R29. Composition dari E49 ke E24
R30. Realization dari E49 ke E11
R31. Specialization dari E62 ke E41
R32. Serving dari E66 ke E61
R33. Composition dari E61 ke E30
R34. Realization dari E61 ke E17
R35. Association dari E55 ke E46
R36. Specialization dari E67 ke E42
R37. Composition dari E43 ke E25
R38. Realization dari E43 ke E13
R39. Specialization dari E63 ke E42
R40. Specialization dari E48 ke E43
R41. Specialization dari E53 ke E42
R42. Serving dari E57 ke E43
R43. Specialization dari E59 ke E42
R44. Realization dari E42 ke E5
R45. Composition dari E38 ke E27
R46. Realization dari E38 ke E15
R47. Serving dari E52 ke E45
R48. Composition dari E45 ke E29
R49. Assignment dari E29 ke E16
R50. Assignment dari E26 ke E14
R51. Assignment dari E24 ke E11
R52. Assignment dari E27 ke E15
R53. Association dari E69 ke E36
R54. Association dari E71 ke E39
R55. Assignment dari E30 ke E17
R56. Assignment dari E25 ke E13
R57. Association dari E72 ke E69
R58. Association dari E72 ke E41
R59. Association dari E72 ke E37
R60. Association dari E72 ke E38
R61. Association dari E72 ke E70
R62. Association dari E72 ke E71
R63. Assignment dari E28 ke E9
R64. Association dari E74 ke E40
R65. Association dari E75 ke E78
R66. Association dari E75 ke E52
R67. Realization dari E75 ke E16
R68. Influence dari E31 ke E7
R69. Specialization dari E50 ke E33
