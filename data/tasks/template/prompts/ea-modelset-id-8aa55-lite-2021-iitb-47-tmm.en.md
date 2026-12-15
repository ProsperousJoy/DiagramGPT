Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 72 elements and 30 relationships.
Title: Lite-2021-IITB-47 TMM

Elements:
E1. Label "Lite-2021-IITB-47 Translation Management Modernization Modernisation de la gestion de la traduction"
E2. SystemSoftware "MultiTrans v2017"
E3. Meaning "Existing Systems In Use"
E4. SystemSoftware "MultiTrans 2017 Admin Console" (inside E2)
E5. SystemSoftware "MultiTrans 2017 Server" (inside E2)
E6. SystemSoftware "MultiTrans 2017 Client" (inside E2)
E7. Label "EA Assessment Due: 2022-01-19"
E8. BusinessObject "IITB Intake Proposal - LITE-2021-IITB-47"
E9. Grouping "LITE-2021-IITB-47 REQUIREMENTS"
E10. Driver "Meet Official Lanaguage Requirements"
E11. Grouping "Microsoft M365 Tenant"
E12. Requirement "R1 - Industry Standard Functionality" (inside E9)
E13. Requirement "R2 - Accessible Interface" (inside E9)
E14. BusinessObject "Document To Be Translated"
E15. BusinessEvent "Request For Translation"
E16. SystemSoftware "SharePoint Online" (inside E11)
E17. SystemSoftware "Mirosoft Office 365 (64-bit) Tools" (inside E11)
E18. Assessment "PMA Review"
E19. Requirement "R3 - O365 (64-bit) Compatibility" (inside E9)
E20. Requirement "R4 - Document Translation" (inside E9)
E21. Goal "Enable Linguistics Services Users"
E22. BusinessProcess "Translation Security Classification"
E23. Meaning "Data Residency: AWS Frankfurt"
E24. Constraint "Unclassified Information ONLY"
E25. BusinessFunction "Workstation Productivity Software Management (WPSM)"
E26. Contract "Trados Studio Licence"
E27. BusinessProcess "Translation Work Assigned"
E28. Device "Desktop Transition Environment & Alignment Tool"
E29. Grouping "RWS Language Cloud - Intelligent Translation Management"
E30. SystemSoftware "Trados Studio" (inside E28)
E31. ApplicationService "RWS Language Cloud" (inside E29)
E32. BusinessProcess "Translation of Content"
E33. DataObject "Termbase" (inside E31)
E34. ApplicationFunction "Translation Memory Management" (inside E31)
E35. ApplicationService "Full Audit Trail" (inside E31)
E36. BusinessCollaboration "Document Translation Linguistics Team"
E37. ApplicationService "RWS Account Security" (inside E29)
E38. BusinessProcess "Translation Review & Validation"
E39. ApplicationInterface "Online Editor" (inside E31)
E40. ApplicationService "Workflow Management Service" (inside E31)
E41. DataObject "UI Log Files" (inside E31)
E42. ApplicationFunction "RWS ID" (inside E37)
E43. ApplicationFunction "Session Timeout" (inside E37)
E44. Stakeholder "RWS Holdings PLC"
E45. TechnologyService "RWS Hosted SaaS"
E46. ApplicationFunction "Federation" (inside E37)
E47. ApplicationFunction "Encryption At Rest" (inside E31)
E48. ApplicationService "Log Monitoring and Retention" (inside E31)
E49. DataObject "Microservices Log Files" (inside E31)
E50. ApplicationFunction "User Permission Management" (inside E37)
E51. BusinessObject "Translated Document"
E52. BusinessProcess "Translation Delivery (Email)"
E53. ApplicationFunction "MFA" (inside E37)
E54. ApplicationComponent "Dashboards, Reports, KPI's" (inside E31)
E55. ApplicationInterface "OOTB Connectors (DropBox)" (inside E31)
E56. ApplicationComponent "Web Portal" (inside E31)
E57. ApplicationFunction "Custom Role Management" (inside E37)
E58. Contract "RWS Service and Support Contract"
E59. ApplicationInterface "SSO Via LDAP" (inside E37)
E60. Grouping "LITE-2021-IITB-47 LANGUAGE WEAVER CLOUD CAPABILITIES"
E61. ApplicationService "RWS Language Weaver Cloud" (inside E29)
E62. BusinessRole "Approved Document Translation User"
E63. Capability "Secure Multilingual Employee Collaboration" (inside E60)
E64. Capability "Instant Translation of Content" (inside E60)
E65. Capability "Multilingual Community Interaction Enablement" (inside E60)
E66. ApplicationService "Neural Machine Translation" (inside E61)
E67. ApplicationFunction "Enterprise-Grade Security & Reliability" (inside E61)
E68. ApplicationFunction "Easily Fits Into Enterprise Workflows" (inside E61)
E69. Capability "Multilingual Capabilities Added to Communication Channels" (inside E60)
E70. Capability "Personalized Enterprise Translation Portal" (inside E60)
E71. ApplicationFunction "RWS Linguistic AI" (inside E61)
E72. ApplicationFunction "Language Pair Chaining" (inside E61)

Relationships:
R1. Association from E18 to E10
R2. Association from E18 to E21
R3. Association from E44 to E45
R4. Association from E44 to E58
R5. Association from E62 to E61
R6. Association from E2 to E3
R7. Association from E36 to E26 "Per Team"
R8. Association from E36 to E31
R9. Association from E36 to E61
R10. Association from E36 to E30
R11. Association from E26 to E30
R12. Association from E45 to E31
R13. Association from E45 to E61
R14. Association from E25 to E26 "Manage Requests"
R15. Association from E25 to E45 "Issues Collaboration"
R16. Association from E23 to E24
R17. Association from E23 to E29
R18. Triggering from E27 to E32
R19. Access with accessType=Write from E15 to E14
R20. Flow from E15 to E31 "Submit"
R21. Triggering from E15 to E22
R22. Triggering from E32 to E38
R23. Access with accessType=Write from E52 to E51
R24. Composition from E31 to E37
R25. Serving from E31 to E32
R26. Serving from E31 to E27 "Manage"
R27. Realization from E61 to E60
R28. Serving from E61 to E32
R29. Triggering from E38 to E52
R30. Triggering from E22 to E27
