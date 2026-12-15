Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 58 elements and 17 relationships.
Title: ESDC SAS - IM (SharePoint) Migration

Elements:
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
E14. SystemSoftware "SharePoint 2010 (System Software)" (inside E11)
E15. SystemSoftware "SharePoint 2010 READ-ONLY (System Software)" (inside E11)
E16. Label "SAME Folder structure as existed when the files were FROZEN by the migration team."
E17. Artifact "SAS Team SharePoint Sub-Site (SAS-SAS) (Artifact)" (inside E14)
E18. Artifact "SAS Team's Current SharePoint Files and Folders (Artifact)" (inside E14)
E19. Artifact "SAS Team SharePoint Sub-Site REDIRECT TO NEW (SAS-SAS) (Artifact)" (inside E15)
E20. Artifact "SAS Team's READ-ONLY SharePoint Files and Folders (Artifact)" (inside E15)
E21. BusinessRole "SAS SharePoint Content Curator (Business Role)"
E22. Grouping "SharePoint Online (365) SAS Custom Groups (Grouping)"
E23. CommunicationNetwork "Microsoft Azure Tenant (Cloud) (Communication Network)"
E24. BusinessRole ""SAS_Contributors" (Custom SharePoint Group) (Business Role)" (inside E22)
E25. Label "Files managed in SP365, for ease of use in Teams, and to more easily collaborate with others, using the MS-Teams interface."
E26. SystemSoftware "Microsoft 365 SharePoint (Online) (System Software)" (inside E23)
E27. Artifact "INTERIM SAS Team SharePoint Files and Folders (Artifact)" (inside E26)
E28. Artifact "SAS Team SharePoint (New) Main-Site (SAS-SAS) (Artifact)" (inside E26)
E29. Artifact "SAS Team's Current (Same) SharePoint Files and Folders (SAS-SAS2) (Artifact)" (inside E26)
E30. Label "New MAIN site for SAS-SAS, which will need to be owned & managed wholly by SAS." (inside E26)
E31. Artifact "SA Team Calendar in SharePoint Online (Artifact)" (inside E26)
E32. BusinessRole ""SAS_DesignerPlus" (Custom SharePoint Group) (Business Role)" (inside E22)
E33. SystemSoftware "Microsoft 365 Teams (System Software)" (inside E23)
E34. Artifact "Microsoft Teams Team: DGIIT - SARA / IITB - SABR (Artifact)" (inside E33)
E35. Artifact "Microsoft Teams Team: SAS-SAS (Artifact)" (inside E33)
E36. CourseOfAction "Investigate Harmonizing SP365 Folders With "SAS-SAS" Team (Course of Action)"
E37. BusinessRole "Enterprise Architect"
E38. Artifact "Microsoft Teams Channel: General (Artifact)" (inside E35)
E39. Artifact "Microsoft Teams Channel: PROJECT (Artifact)" (inside E35)
E40. Artifact "Microsoft Teams Meeting Chats: <ANY,ALL> (Artifact)" (inside E33)
E41. Artifact "Microsoft Teams Channel: SARA-SA - SABR-SA (Artifact)" (inside E34)
E42. Artifact "Microsoft Teams Group Chats: <ANY,ALL> (Artifact)" (inside E33)
E43. Artifact "Microsoft Teams Channel: DA CoP (Artifact)" (inside E35)
E44. Artifact "Microsoft Teams Channel: SA ONBOARDING (Artifact)" (inside E35)
E45. Artifact "Microsoft Teams 1-to-1 Chats: <ANY,ALL> (Artifact)" (inside E33)
E46. Artifact "Microsoft Teams Channel: GC EARB (Artifact)" (inside E35)
E47. Artifact "Microsoft Teams Channel: <OTHERS> (Artifact)" (inside E35)
E48. SystemSoftware "Microsoft 365 Stream (System Software)" (inside E23)
E49. SystemSoftware "Microsoft 365 OneNote (System Software)" (inside E23)
E50. SystemSoftware "Microsoft 365 Lists (System Software)" (inside E23)
E51. SystemSoftware "Microsoft 365 OneDrive (System Software)" (inside E23)
E52. SystemSoftware "Microsoft 365 Forms (System Software)" (inside E23)
E53. SystemSoftware "Microsoft 365 Azure DevOps (System Software)" (inside E23)
E54. BusinessRole "SAS ADO Content Curator (Business Role)"
E55. BusinessRole "ADO User (Business Role)"
E56. BusinessRole "ADO Administration (Business Role)"
E57. BusinessRole "ADO Operations (Business Role)"
E58. BusinessRole "ADO CI/CD Steward (Business Role)"

Relationships:
R1. Flow from E5 to E8
R2. Association from E17 to E28
R3. Association from E18 to E29
R4. Association from E37 to E14
R5. Association from E37 to E33
R6. Association from E37 to E26
R7. Association from E28 to E21
R8. Association from E29 to E35
R9. Association from E29 to E21
R10. Line from E30 to E28
R11. Serving from E53 to E54
R12. Flow from E6 to E10
R13. Flow from E8 to E9
R14. Realization from E9 to E6
R15. Line from E25 to E27
R16. Association from E12 to E7
R17. Line from E16 to E29
