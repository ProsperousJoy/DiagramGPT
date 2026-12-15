Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 46 elemen dan 9 hubungan.
Judul: ESDC SAS - IM (M365) Ongoing

Elemen:
E1. Label "Diagram Audience: EA Team (SAS, ESA, IA) Diagram Purpose: For discussion purposes only (e.g. SAS' M365 Playbook)"
E2. Label "Enterprise Architecture Team SAS M365 Playbook (SharePoint, Teams, ADO, etc.) - Topology"
E3. Label "DRAFT"
E4. Label "v0.1.20210916"
E5. CommunicationNetwork "Microsoft Azure Tenant (Cloud) (Communication Network)"
E6. CommunicationNetwork "ESDC Network (On Premises) (Communication Network)"
E7. Grouping "SharePoint Online (365) SAS Custom Groups (Grouping)"
E8. SystemSoftware "Microsoft 365 SharePoint (Online) (System Software)" (di dalam E5)
E9. SystemSoftware "SharePoint 2010 READ-ONLY (System Software)" (di dalam E6)
E10. Artifact "SAS Team SharePoint (New) Main-Site (SAS-SAS) (Artifact)" (di dalam E8)
E11. Artifact "SAS Team's Current (Same) SharePoint Files and Folders (SAS-SAS2) (Artifact)" (di dalam E8)
E12. Artifact "ESDC EA CoP's SharePoint Files and Folders (ESDC EA CoP's) (Artifact)" (di dalam E8)
E13. BusinessRole ""SAS_Contributors" (Custom SharePoint Group) (Business Role)" (di dalam E7)
E14. Artifact "SA Team Calendar in SharePoint Online (Artifact)" (di dalam E8)
E15. Artifact "SAS Team SharePoint Sub-Site REDIRECT TO NEW (SAS-SAS) (Artifact)" (di dalam E9)
E16. Artifact "SAS Team's READ-ONLY SharePoint Files and Folders (Artifact)" (di dalam E9)
E17. BusinessRole ""SAS_DesignerPlus" (Custom SharePoint Group) (Business Role)" (di dalam E7)
E18. SystemSoftware "Microsoft 365 Teams (System Software)" (di dalam E5)
E19. Label ""Frozen" SharePoint 2010 Content will only temporarily be kept."
E20. Artifact "Microsoft Teams Team: SAS-SAS (Artifact)" (di dalam E18)
E21. Artifact "Microsoft Teams Team: EA CoP's (Artifact)" (di dalam E18)
E22. Artifact "Microsoft Teams Meeting Chats: <ANY,ALL> (Artifact)" (di dalam E18)
E23. BusinessRole "SAS SharePoint Content Curator (Business Role)"
E24. Artifact "Microsoft Teams Channel: General (Artifact)" (di dalam E20)
E25. Artifact "Microsoft Teams Channel: PROJECT (Artifact)" (di dalam E20)
E26. Artifact "Microsoft Teams Channel: DA-CoP (Artifact)" (di dalam E21)
E27. Artifact "Microsoft Teams Group Chats: <ANY,ALL> (Artifact)" (di dalam E18)
E28. BusinessRole "Enterprise Architect"
E29. Artifact "Microsoft Teams Channel: DA CoP (Artifact)" (di dalam E20)
E30. Artifact "Microsoft Teams Channel: SA ONBOARDING (Artifact)" (di dalam E20)
E31. Artifact "Microsoft Teams Team: ESA WG (Artifact)" (di dalam E18)
E32. Artifact "Microsoft Teams Channels: [VARIOUS] (Artifact)" (di dalam E31)
E33. Artifact "Microsoft Teams Channel: GC EARB (Artifact)" (di dalam E20)
E34. Artifact "Microsoft Teams Channel: <OTHERS> (Artifact)" (di dalam E20)
E35. Artifact "Microsoft Teams 1-to-1 Chats: <ANY,ALL> (Artifact)" (di dalam E18)
E36. BusinessRole "SAS ADO Content Curator (Business Role)"
E37. SystemSoftware "Microsoft 365 Azure DevOps (System Software)" (di dalam E5)
E38. SystemSoftware "Microsoft 365 Stream (System Software)" (di dalam E5)
E39. SystemSoftware "Microsoft 365 Forms (System Software)" (di dalam E5)
E40. SystemSoftware "Microsoft 365 OneNote (System Software)" (di dalam E5)
E41. BusinessRole "ADO User (Business Role)"
E42. BusinessRole "ADO Administration (Business Role)"
E43. BusinessRole "ADO Operations (Business Role)"
E44. BusinessRole "ADO CI/CD Steward (Business Role)"
E45. SystemSoftware "Microsoft 365 OneDrive (System Software)" (di dalam E5)
E46. SystemSoftware "Microsoft 365 Lists (System Software)" (di dalam E5)

Hubungan:
R1. Association dari E28 ke E18
R2. Association dari E28 ke E8
R3. Association dari E10 ke E23
R4. Association dari E11 ke E20
R5. Association dari E11 ke E23
R6. Association dari E20 ke E10 "SharePoint Tab"
R7. Association dari E21 ke E12
R8. Serving dari E37 ke E36
R9. Line dari E19 ke E9
