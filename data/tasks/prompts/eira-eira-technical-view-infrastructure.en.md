Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 78 elements and 69 relationships.
Title: Technical view - infrastructure

Elements:
E1. Container "Semantic Functional content"
E2. Container "Technical Application Functional content"
E3. Representation "Representation" (inside E1)
E4. ApplicationService "Digital Solution Service" (inside E2)
E5. DataObject "Data" (inside E3)
E6. ApplicationComponent "Digital Solution Component" (inside E2)
E7. Grouping "Technology Infrastructure Functional content"
E8. Location "Outsourcing"
E9. TechnologyService "Computing Hosting, Networking, and Data Hosting Infrastructure" (inside E7)
E10. Container "Organisational view"
E11. TechnologyService "Application Service" (inside E9)
E12. TechnologyService "Saas" (inside E8)
E13. TechnologyService "Data Access Service" (inside E9)
E14. TechnologyService "Intranet Service" (inside E9)
E15. TechnologyService "Remote Desktop Service" (inside E9)
E16. TechnologyService "VPN Service" (inside E9)
E17. TechnologyService "Web Service" (inside E9)
E18. TechnologyService "PaaS" (inside E12)
E19. BusinessRole "Digital Public Service Delivery Consumer" (inside E10)
E20. BusinessRole "Digital Public Service Delivery Provider" (inside E10)
E21. Contract "Specific Agreement" (inside E10)
E22. TechnologyService "IaaS" (inside E18)
E23. Location "On Premise Facility"
E24. TechnologyInterface "Application Interface" (inside E23)
E25. TechnologyInterface "Data Interface" (inside E23)
E26. TechnologyInterface "Intranetwork Service" (inside E23)
E27. TechnologyInterface "Remote Desktop Interface" (inside E23)
E28. TechnologyInterface "Terminal Interface" (inside E23)
E29. TechnologyInterface "VPN Interface" (inside E23)
E30. TechnologyInterface "Internet Interface" (inside E23)
E31. Grouping "Technology Infrastructure Governance content"
E32. Container "Legal view"
E33. Contract "Technical Agreement" (inside E31)
E34. BusinessObject "Shared Legal Framework" (inside E32)
E35. Grouping "Server, Storage, Virtualization" (inside E23)
E36. Node "Data Server" (inside E35)
E37. Node "Intranet Server" (inside E35)
E38. Node "Remote Desktop Services Server" (inside E35)
E39. Node "Virtual Private Network Server" (inside E35)
E40. Node "Web Server" (inside E35)
E41. Node "Application Server" (inside E35)
E42. Artifact "Data Space" (inside E36)
E43. SystemSoftware "Host Data Management" (inside E36)
E44. Artifact "Internal Website" (inside E37)
E45. SystemSoftware "VPN Application" (inside E39)
E46. Artifact "External Website" (inside E40)
E47. Node "Front-end Firewall" (inside E40)
E48. SystemSoftware "Data Virtualization" (inside E36)
E49. SystemSoftware "Host Application" (inside E41)
E50. Contract "Technical Interoperability Agreement" (inside E31)
E51. Principle "Architecture Principle"
E52. SystemSoftware "VPN Server Environment" (inside E39)
E53. Artifact "Data Warehouse" (inside E36)
E54. Artifact "Internal Web Application Database" (inside E37)
E55. Artifact "External Web Application Database" (inside E40)
E56. SystemSoftware "Application Server Software Environment" (inside E41)
E57. SystemSoftware "Data Server Software Environment" (inside E36)
E58. Requirement "Detail-Level Architecture Requirement"
E59. Artifact "Data Lake" (inside E36)
E60. SystemSoftware "Intranet Application" (inside E37)
E61. SystemSoftware "Web Application" (inside E40)
E62. Node "High Performance Server" (inside E35)
E63. Artifact "Data Hub" (inside E36)
E64. DataObject "Solution Specification"
E65. SystemSoftware "Intranet Server Environment" (inside E37)
E66. SystemSoftware "Web Server Environment" (inside E40)
E67. Artifact "Triplestore" (inside E36)
E68. Meaning "Knowledge" (inside E67)
E69. Node "Back-end Firewall" (inside E23)
E70. Device "User Terminal" (inside E23)
E71. Node "Extranet Firewall" (inside E23)
E72. CommunicationNetwork "Enterprise Service Bus" (inside E23)
E73. Device "Sensor"
E74. CommunicationNetwork "Internet"
E75. Path "VPN Path" (inside E74)
E76. Device "Smart Device"
E77. Device "VPN Client Device"
E78. SystemSoftware "VPN Client" (inside E77)

Relationships:
R1. Influence from E34 to E7
R2. Influence from E34 to E31
R3. Realization from E6 to E4
R4. Access with accessType=Write from E4 to E5
R5. Association from E19 to E33
R6. Association from E20 to E33
R7. Composition from E21 to E33
R8. Influence from E51 to E58
R9. Influence from E51 to E7
R10. Influence from E51 to E31
R11. Association from E58 to E7 "Adds granularity"
R12. Association from E58 to E31 "Adds granularity"
R13. Realization from E64 to E58
R14. Flow from E9 to E72
R15. Serving from E9 to E6
R16. Access with accessType=Write from E13 to E42
R17. Access with accessType=Write from E14 to E44
R18. Access with accessType=Write from E17 to E46
R19. Association from E76 to E74
R20. Association from E73 to E74
R21. Realization from E12 to E4
R22. Serving from E18 to E9
R23. Serving from E22 to E35
R24. Composition from E70 to E28
R25. Association from E54 to E44
R26. Serving from E65 to E60
R27. Composition from E60 to E26
R28. Realization from E60 to E14
R29. Composition from E49 to E24
R30. Realization from E49 to E11
R31. Specialization from E62 to E41
R32. Serving from E66 to E61
R33. Composition from E61 to E30
R34. Realization from E61 to E17
R35. Association from E55 to E46
R36. Specialization from E67 to E42
R37. Composition from E43 to E25
R38. Realization from E43 to E13
R39. Specialization from E63 to E42
R40. Specialization from E48 to E43
R41. Specialization from E53 to E42
R42. Serving from E57 to E43
R43. Specialization from E59 to E42
R44. Realization from E42 to E5
R45. Composition from E38 to E27
R46. Realization from E38 to E15
R47. Serving from E52 to E45
R48. Composition from E45 to E29
R49. Assignment from E29 to E16
R50. Assignment from E26 to E14
R51. Assignment from E24 to E11
R52. Assignment from E27 to E15
R53. Association from E69 to E36
R54. Association from E71 to E39
R55. Assignment from E30 to E17
R56. Assignment from E25 to E13
R57. Association from E72 to E69
R58. Association from E72 to E41
R59. Association from E72 to E37
R60. Association from E72 to E38
R61. Association from E72 to E70
R62. Association from E72 to E71
R63. Assignment from E28 to E9
R64. Association from E74 to E40
R65. Association from E75 to E78
R66. Association from E75 to E52
R67. Realization from E75 to E16
R68. Influence from E31 to E7
R69. Specialization from E50 to E33
