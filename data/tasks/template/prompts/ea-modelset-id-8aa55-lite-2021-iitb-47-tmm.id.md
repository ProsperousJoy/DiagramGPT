Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 72 elemen dan 30 hubungan.
Judul: Lite-2021-IITB-47 TMM

Elemen:
E1. Label "Lite-2021-IITB-47 Translation Management Modernization Modernisation de la gestion de la traduction"
E2. SystemSoftware "MultiTrans v2017"
E3. Meaning "Existing Systems In Use"
E4. SystemSoftware "MultiTrans 2017 Admin Console" (di dalam E2)
E5. SystemSoftware "MultiTrans 2017 Server" (di dalam E2)
E6. SystemSoftware "MultiTrans 2017 Client" (di dalam E2)
E7. Label "EA Assessment Due: 2022-01-19"
E8. BusinessObject "IITB Intake Proposal - LITE-2021-IITB-47"
E9. Grouping "LITE-2021-IITB-47 REQUIREMENTS"
E10. Driver "Meet Official Lanaguage Requirements"
E11. Grouping "Microsoft M365 Tenant"
E12. Requirement "R1 - Industry Standard Functionality" (di dalam E9)
E13. Requirement "R2 - Accessible Interface" (di dalam E9)
E14. BusinessObject "Document To Be Translated"
E15. BusinessEvent "Request For Translation"
E16. SystemSoftware "SharePoint Online" (di dalam E11)
E17. SystemSoftware "Mirosoft Office 365 (64-bit) Tools" (di dalam E11)
E18. Assessment "PMA Review"
E19. Requirement "R3 - O365 (64-bit) Compatibility" (di dalam E9)
E20. Requirement "R4 - Document Translation" (di dalam E9)
E21. Goal "Enable Linguistics Services Users"
E22. BusinessProcess "Translation Security Classification"
E23. Meaning "Data Residency: AWS Frankfurt"
E24. Constraint "Unclassified Information ONLY"
E25. BusinessFunction "Workstation Productivity Software Management (WPSM)"
E26. Contract "Trados Studio Licence"
E27. BusinessProcess "Translation Work Assigned"
E28. Device "Desktop Transition Environment & Alignment Tool"
E29. Grouping "RWS Language Cloud - Intelligent Translation Management"
E30. SystemSoftware "Trados Studio" (di dalam E28)
E31. ApplicationService "RWS Language Cloud" (di dalam E29)
E32. BusinessProcess "Translation of Content"
E33. DataObject "Termbase" (di dalam E31)
E34. ApplicationFunction "Translation Memory Management" (di dalam E31)
E35. ApplicationService "Full Audit Trail" (di dalam E31)
E36. BusinessCollaboration "Document Translation Linguistics Team"
E37. ApplicationService "RWS Account Security" (di dalam E29)
E38. BusinessProcess "Translation Review & Validation"
E39. ApplicationInterface "Online Editor" (di dalam E31)
E40. ApplicationService "Workflow Management Service" (di dalam E31)
E41. DataObject "UI Log Files" (di dalam E31)
E42. ApplicationFunction "RWS ID" (di dalam E37)
E43. ApplicationFunction "Session Timeout" (di dalam E37)
E44. Stakeholder "RWS Holdings PLC"
E45. TechnologyService "RWS Hosted SaaS"
E46. ApplicationFunction "Federation" (di dalam E37)
E47. ApplicationFunction "Encryption At Rest" (di dalam E31)
E48. ApplicationService "Log Monitoring and Retention" (di dalam E31)
E49. DataObject "Microservices Log Files" (di dalam E31)
E50. ApplicationFunction "User Permission Management" (di dalam E37)
E51. BusinessObject "Translated Document"
E52. BusinessProcess "Translation Delivery (Email)"
E53. ApplicationFunction "MFA" (di dalam E37)
E54. ApplicationComponent "Dashboards, Reports, KPI's" (di dalam E31)
E55. ApplicationInterface "OOTB Connectors (DropBox)" (di dalam E31)
E56. ApplicationComponent "Web Portal" (di dalam E31)
E57. ApplicationFunction "Custom Role Management" (di dalam E37)
E58. Contract "RWS Service and Support Contract"
E59. ApplicationInterface "SSO Via LDAP" (di dalam E37)
E60. Grouping "LITE-2021-IITB-47 LANGUAGE WEAVER CLOUD CAPABILITIES"
E61. ApplicationService "RWS Language Weaver Cloud" (di dalam E29)
E62. BusinessRole "Approved Document Translation User"
E63. Capability "Secure Multilingual Employee Collaboration" (di dalam E60)
E64. Capability "Instant Translation of Content" (di dalam E60)
E65. Capability "Multilingual Community Interaction Enablement" (di dalam E60)
E66. ApplicationService "Neural Machine Translation" (di dalam E61)
E67. ApplicationFunction "Enterprise-Grade Security & Reliability" (di dalam E61)
E68. ApplicationFunction "Easily Fits Into Enterprise Workflows" (di dalam E61)
E69. Capability "Multilingual Capabilities Added to Communication Channels" (di dalam E60)
E70. Capability "Personalized Enterprise Translation Portal" (di dalam E60)
E71. ApplicationFunction "RWS Linguistic AI" (di dalam E61)
E72. ApplicationFunction "Language Pair Chaining" (di dalam E61)

Hubungan:
R1. Association dari E18 ke E10
R2. Association dari E18 ke E21
R3. Association dari E44 ke E45
R4. Association dari E44 ke E58
R5. Association dari E62 ke E61
R6. Association dari E2 ke E3
R7. Association dari E36 ke E26 "Per Team"
R8. Association dari E36 ke E31
R9. Association dari E36 ke E61
R10. Association dari E36 ke E30
R11. Association dari E26 ke E30
R12. Association dari E45 ke E31
R13. Association dari E45 ke E61
R14. Association dari E25 ke E26 "Manage Requests"
R15. Association dari E25 ke E45 "Issues Collaboration"
R16. Association dari E23 ke E24
R17. Association dari E23 ke E29
R18. Triggering dari E27 ke E32
R19. Access dengan accessType=Write dari E15 ke E14
R20. Flow dari E15 ke E31 "Submit"
R21. Triggering dari E15 ke E22
R22. Triggering dari E32 ke E38
R23. Access dengan accessType=Write dari E52 ke E51
R24. Composition dari E31 ke E37
R25. Serving dari E31 ke E32
R26. Serving dari E31 ke E27 "Manage"
R27. Realization dari E61 ke E60
R28. Serving dari E61 ke E32
R29. Triggering dari E38 ke E52
R30. Triggering dari E22 ke E27
