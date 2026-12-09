Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 58 elemen dan 17 hubungan.
Judul: ESDC SAS - IM (SharePoint) Migration

Elemen:
E1. Label "NOT ENDORSED"
E2. Label "Diagram Audience: EA Team (SAS, ESA, IA) Diagram Purpose: For discussion purposes only (e.g. HOW migration will take place)"
E3. Label "Enterprise Architecture Team SAS - Migration From SharePoint 2010 (On Premises) To SharePoint Online (M365)"
E4. Label "v0.1.20210908"
E5. Plateau "CURRENT State SharePoint Topology (Plateau)"
E6. Plateau "MIGRATED State SharePoint Topology (Plateau)"
E7. Assessment "SAS SharePoint 2010 Migration Report (Assessment)"
E8. WorkPackage "SAS Team Prep Work (Work Package)"
E9. WorkPackage "Wave 3 IM Migration (Work Package)"
E10. WorkPackage "Validate and GO! (Work Package)"
E11. CommunicationNetwork "ESDC Network (On Premises) (Communication Network)"
E12. Meaning ""Simple Site" (Meaning)"
E13. CourseOfAction "Obtain Help From The SharePoint Migration Team (Course of Action)"
E14. SystemSoftware "SharePoint 2010 (System Software)" (di dalam E11)
E15. SystemSoftware "SharePoint 2010 READ-ONLY (System Software)" (di dalam E11)
E16. Label "SAME Folder structure as existed when the files were FROZEN by the migration team."
E17. Artifact "SAS Team SharePoint Sub-Site (SAS-SAS) (Artifact)" (di dalam E14)
E18. Artifact "SAS Team's Current SharePoint Files and Folders (Artifact)" (di dalam E14)
E19. Artifact "SAS Team SharePoint Sub-Site REDIRECT TO NEW (SAS-SAS) (Artifact)" (di dalam E15)
E20. Artifact "SAS Team's READ-ONLY SharePoint Files and Folders (Artifact)" (di dalam E15)
E21. BusinessRole "SAS SharePoint Content Curator (Business Role)"
E22. Grouping "SharePoint Online (365) SAS Custom Groups (Grouping)"
E23. CommunicationNetwork "Microsoft Azure Tenant (Cloud) (Communication Network)"
E24. BusinessRole ""SAS_Contributors" (Custom SharePoint Group) (Business Role)" (di dalam E22)
E25. Label "Files managed in SP365, for ease of use in Teams, and to more easily collaborate with others, using the MS-Teams interface."
E26. SystemSoftware "Microsoft 365 SharePoint (Online) (System Software)" (di dalam E23)
E27. Artifact "INTERIM SAS Team SharePoint Files and Folders (Artifact)" (di dalam E26)
E28. Artifact "SAS Team SharePoint (New) Main-Site (SAS-SAS) (Artifact)" (di dalam E26)
E29. Artifact "SAS Team's Current (Same) SharePoint Files and Folders (SAS-SAS2) (Artifact)" (di dalam E26)
E30. Label "New MAIN site for SAS-SAS, which will need to be owned & managed wholly by SAS." (di dalam E26)
E31. Artifact "SA Team Calendar in SharePoint Online (Artifact)" (di dalam E26)
E32. BusinessRole ""SAS_DesignerPlus" (Custom SharePoint Group) (Business Role)" (di dalam E22)
E33. SystemSoftware "Microsoft 365 Teams (System Software)" (di dalam E23)
E34. Artifact "Microsoft Teams Team: DGIIT - SARA / IITB - SABR (Artifact)" (di dalam E33)
E35. Artifact "Microsoft Teams Team: SAS-SAS (Artifact)" (di dalam E33)
E36. CourseOfAction "Investigate Harmonizing SP365 Folders With "SAS-SAS" Team (Course of Action)"
E37. BusinessRole "Enterprise Architect"
E38. Artifact "Microsoft Teams Channel: General (Artifact)" (di dalam E35)
E39. Artifact "Microsoft Teams Channel: PROJECT (Artifact)" (di dalam E35)
E40. Artifact "Microsoft Teams Meeting Chats: <ANY,ALL> (Artifact)" (di dalam E33)
E41. Artifact "Microsoft Teams Channel: SARA-SA - SABR-SA (Artifact)" (di dalam E34)
E42. Artifact "Microsoft Teams Group Chats: <ANY,ALL> (Artifact)" (di dalam E33)
E43. Artifact "Microsoft Teams Channel: DA CoP (Artifact)" (di dalam E35)
E44. Artifact "Microsoft Teams Channel: SA ONBOARDING (Artifact)" (di dalam E35)
E45. Artifact "Microsoft Teams 1-to-1 Chats: <ANY,ALL> (Artifact)" (di dalam E33)
E46. Artifact "Microsoft Teams Channel: GC EARB (Artifact)" (di dalam E35)
E47. Artifact "Microsoft Teams Channel: <OTHERS> (Artifact)" (di dalam E35)
E48. SystemSoftware "Microsoft 365 Stream (System Software)" (di dalam E23)
E49. SystemSoftware "Microsoft 365 OneNote (System Software)" (di dalam E23)
E50. SystemSoftware "Microsoft 365 Lists (System Software)" (di dalam E23)
E51. SystemSoftware "Microsoft 365 OneDrive (System Software)" (di dalam E23)
E52. SystemSoftware "Microsoft 365 Forms (System Software)" (di dalam E23)
E53. SystemSoftware "Microsoft 365 Azure DevOps (System Software)" (di dalam E23)
E54. BusinessRole "SAS ADO Content Curator (Business Role)"
E55. BusinessRole "ADO User (Business Role)"
E56. BusinessRole "ADO Administration (Business Role)"
E57. BusinessRole "ADO Operations (Business Role)"
E58. BusinessRole "ADO CI/CD Steward (Business Role)"

Hubungan:
R1. Flow dari E5 ke E8
R2. Association dari E17 ke E28
R3. Association dari E18 ke E29
R4. Association dari E37 ke E14
R5. Association dari E37 ke E33
R6. Association dari E37 ke E26
R7. Association dari E28 ke E21
R8. Association dari E29 ke E35
R9. Association dari E29 ke E21
R10. Line dari E30 ke E28
R11. Serving dari E53 ke E54
R12. Flow dari E6 ke E10
R13. Flow dari E8 ke E9
R14. Realization dari E9 ke E6
R15. Line dari E25 ke E27
R16. Association dari E12 ke E7
R17. Line dari E16 ke E29
