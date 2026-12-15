Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 47 elements and 25 relationships.
Title: SharePoint Role Based Access (Main-Ongoing)

Elements:
E1. Label "SharePoint Online / M365 Permission Levels"
E2. Label "'Main' SharePoint Site"
E3. Grouping "SharePoint Online (365) SAS Custom Groups (Grouping)"
E4. Label "v0.1.20210916"
E5. BusinessRole ""SAS_Collaborators" (SharePoint Group) (Business Role)" (inside E3)
E6. Label "Diagram Audience: EA Team (SAS, ESA, IA) Diagram Purpose: For discussion purposes only (e.g. HOW we use M365 / SharePoint)"
E7. BusinessCollaboration "Enterprise Architecture Practitioners"
E8. Grouping "SharePoint Online (365) Permission Levels (Grouping)"
E9. BusinessRole ""SAS_Contributors" (Custom SharePoint Group) (Business Role)" (inside E3)
E10. BusinessRole "Enterprise Architect" (inside E7)
E11. BusinessRole "SAS SharePoint Content Curator (Business Role)"
E12. BusinessRole "ContributeWithoutDelete (SharePoint Permission) (Business Role)" (inside E8)
E13. BusinessRole ""SAS_DesignerPlus" (Custom SharePoint Group) (Business Role)" (inside E3)
E14. BusinessRole "Business Architect" (inside E7)
E15. BusinessRole "DesignerPlus (SharePoint Permission) (Business Role)" (inside E8)
E16. BusinessRole ""SAS_Owners" (Custom SharePoint Group) (Business Role)" (inside E3)
E17. BusinessRole "Information Architect" (inside E7)
E18. CourseOfAction "Keep SharePoint Access and Permissions Up-To-Date (Course of Action)"
E19. BusinessRole "APM_DesignerPlus (SharePoint Permission) (Business Role)" (inside E8)
E20. Label "NOTE: Users with DesignPlus permission are able to add others to the same permission group ("SAS_Design")."
E21. Grouping "SharePoint (365) Online Groups (Grouping)"
E22. BusinessRole "Application Architect" (inside E7)
E23. BusinessRole "TechArch_Contributors (Custom SharePoint Group) (Business Role)" (inside E21)
E24. BusinessRole "CSDContributers (SharePoint Permission) (Business Role)" (inside E8)
E25. BusinessRole "Technology Architect" (inside E7)
E26. BusinessRole "Departmental SharePoint Site Administration and Support (Business Role)"
E27. BusinessRole "APM_DesignerPlus (Custom SharePoint Group) (Business Role)" (inside E21)
E28. BusinessRole "Full Control [NOT AVAILABLE] (SharePoint Permission) (Business Role)" (inside E8)
E29. BusinessRole "Security Architect" (inside E7)
E30. BusinessRole "View Web Site Statistics (SharePoint Permission) (Business Role)" (inside E8)
E31. BusinessRole "CSD_Contributers (Custom SharePoint Group) (Business Role)" (inside E21)
E32. Principle "No User Should Have Full Control Permissions (Principle)"
E33. BusinessRole "Design (SharePoint Permission) (Business Role)" (inside E8)
E34. BusinessRole "CSD_Owners (Custom SharePoint Group) (Business Role)" (inside E21)
E35. BusinessRole "Edit (SharePoint Permission) (Business Role)" (inside E8)
E36. BusinessRole "CSD_Designers (Custom SharePoint Group) (Business Role)" (inside E21)
E37. BusinessRole "ESDC User"
E38. BusinessRole "Contribute (SharePoint Permission) (Business Role)" (inside E8)
E39. BusinessRole "CDO Contributors (Custom SharePoint Group) (Business Role)" (inside E21)
E40. BusinessRole "Read (SharePoint Permission) (Business Role)" (inside E8)
E41. BusinessRole "Everyone EXCEPT External Users (DOMAIN Group) (Business Role)" (inside E21)
E42. BusinessRole "Restricted View (SharePoint Permission) (Business Role)" (inside E8)
E43. BusinessRole "SecurityReponse_WG (Custom SharePoint Group) (Business Role)" (inside E21)
E44. BusinessRole "Limited Access [DEFAULT] (SharePoint Permission) (Business Role)" (inside E8)
E45. BusinessRole "Viewers (Custom SharePoint Group) (Business Role)" (inside E21)
E46. BusinessRole "View Only (SharePoint Permission) (Business Role)" (inside E8)
E47. BusinessRole "NOT ACTIVE: ALL Users (includes PUBLIC) (SharePoint Group) (Business Role)" (inside E21)

Relationships:
R1. Association from E7 to E5 "Collaboration"
R2. Association from E10 to E13 "Some EA's"
R3. Specialization from E10 to E11
R4. Association from E10 to E9 "Basic Permission"
R5. Association from E26 to E28
R6. Association from E37 to E41
R7. Association from E21 to E44 "BASIC DEFAULT"
R8. Association from E41 to E40
R9. Association from E31 to E24
R10. Association from E27 to E19
R11. Association from E34 to E28
R12. Association from E45 to E46
R13. Association from E43 to E33
R14. Association from E39 to E38
R15. Association from E36 to E33
R16. Association from E36 to E30
R17. Association from E23 to E12
R18. Association from E32 to E28
R19. Association from E3 to E44
R20. Association from E9 to E33
R21. Association from E9 to E38
R22. Association from E13 to E15
R23. Association from E16 to E28
R24. Association from E5 to E12
R25. Realization from E11 to E18
