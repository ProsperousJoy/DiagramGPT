Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 47 elemen dan 25 hubungan.
Judul: SharePoint Role Based Access (Main-Ongoing)

Elemen:
E1. Label "SharePoint Online / M365 Permission Levels"
E2. Label "'Main' SharePoint Site"
E3. Grouping "SharePoint Online (365) SAS Custom Groups (Grouping)"
E4. Label "v0.1.20210916"
E5. BusinessRole ""SAS_Collaborators" (SharePoint Group) (Business Role)" (di dalam E3)
E6. Label "Diagram Audience: EA Team (SAS, ESA, IA) Diagram Purpose: For discussion purposes only (e.g. HOW we use M365 / SharePoint)"
E7. BusinessCollaboration "Enterprise Architecture Practitioners"
E8. Grouping "SharePoint Online (365) Permission Levels (Grouping)"
E9. BusinessRole ""SAS_Contributors" (Custom SharePoint Group) (Business Role)" (di dalam E3)
E10. BusinessRole "Enterprise Architect" (di dalam E7)
E11. BusinessRole "SAS SharePoint Content Curator (Business Role)"
E12. BusinessRole "ContributeWithoutDelete (SharePoint Permission) (Business Role)" (di dalam E8)
E13. BusinessRole ""SAS_DesignerPlus" (Custom SharePoint Group) (Business Role)" (di dalam E3)
E14. BusinessRole "Business Architect" (di dalam E7)
E15. BusinessRole "DesignerPlus (SharePoint Permission) (Business Role)" (di dalam E8)
E16. BusinessRole ""SAS_Owners" (Custom SharePoint Group) (Business Role)" (di dalam E3)
E17. BusinessRole "Information Architect" (di dalam E7)
E18. CourseOfAction "Keep SharePoint Access and Permissions Up-To-Date (Course of Action)"
E19. BusinessRole "APM_DesignerPlus (SharePoint Permission) (Business Role)" (di dalam E8)
E20. Label "NOTE: Users with DesignPlus permission are able to add others to the same permission group ("SAS_Design")."
E21. Grouping "SharePoint (365) Online Groups (Grouping)"
E22. BusinessRole "Application Architect" (di dalam E7)
E23. BusinessRole "TechArch_Contributors (Custom SharePoint Group) (Business Role)" (di dalam E21)
E24. BusinessRole "CSDContributers (SharePoint Permission) (Business Role)" (di dalam E8)
E25. BusinessRole "Technology Architect" (di dalam E7)
E26. BusinessRole "Departmental SharePoint Site Administration and Support (Business Role)"
E27. BusinessRole "APM_DesignerPlus (Custom SharePoint Group) (Business Role)" (di dalam E21)
E28. BusinessRole "Full Control [NOT AVAILABLE] (SharePoint Permission) (Business Role)" (di dalam E8)
E29. BusinessRole "Security Architect" (di dalam E7)
E30. BusinessRole "View Web Site Statistics (SharePoint Permission) (Business Role)" (di dalam E8)
E31. BusinessRole "CSD_Contributers (Custom SharePoint Group) (Business Role)" (di dalam E21)
E32. Principle "No User Should Have Full Control Permissions (Principle)"
E33. BusinessRole "Design (SharePoint Permission) (Business Role)" (di dalam E8)
E34. BusinessRole "CSD_Owners (Custom SharePoint Group) (Business Role)" (di dalam E21)
E35. BusinessRole "Edit (SharePoint Permission) (Business Role)" (di dalam E8)
E36. BusinessRole "CSD_Designers (Custom SharePoint Group) (Business Role)" (di dalam E21)
E37. BusinessRole "ESDC User"
E38. BusinessRole "Contribute (SharePoint Permission) (Business Role)" (di dalam E8)
E39. BusinessRole "CDO Contributors (Custom SharePoint Group) (Business Role)" (di dalam E21)
E40. BusinessRole "Read (SharePoint Permission) (Business Role)" (di dalam E8)
E41. BusinessRole "Everyone EXCEPT External Users (DOMAIN Group) (Business Role)" (di dalam E21)
E42. BusinessRole "Restricted View (SharePoint Permission) (Business Role)" (di dalam E8)
E43. BusinessRole "SecurityReponse_WG (Custom SharePoint Group) (Business Role)" (di dalam E21)
E44. BusinessRole "Limited Access [DEFAULT] (SharePoint Permission) (Business Role)" (di dalam E8)
E45. BusinessRole "Viewers (Custom SharePoint Group) (Business Role)" (di dalam E21)
E46. BusinessRole "View Only (SharePoint Permission) (Business Role)" (di dalam E8)
E47. BusinessRole "NOT ACTIVE: ALL Users (includes PUBLIC) (SharePoint Group) (Business Role)" (di dalam E21)

Hubungan:
R1. Association dari E7 ke E5 "Collaboration"
R2. Association dari E10 ke E13 "Some EA's"
R3. Specialization dari E10 ke E11
R4. Association dari E10 ke E9 "Basic Permission"
R5. Association dari E26 ke E28
R6. Association dari E37 ke E41
R7. Association dari E21 ke E44 "BASIC DEFAULT"
R8. Association dari E41 ke E40
R9. Association dari E31 ke E24
R10. Association dari E27 ke E19
R11. Association dari E34 ke E28
R12. Association dari E45 ke E46
R13. Association dari E43 ke E33
R14. Association dari E39 ke E38
R15. Association dari E36 ke E33
R16. Association dari E36 ke E30
R17. Association dari E23 ke E12
R18. Association dari E32 ke E28
R19. Association dari E3 ke E44
R20. Association dari E9 ke E33
R21. Association dari E9 ke E38
R22. Association dari E13 ke E15
R23. Association dari E16 ke E28
R24. Association dari E5 ke E12
R25. Realization dari E11 ke E18
