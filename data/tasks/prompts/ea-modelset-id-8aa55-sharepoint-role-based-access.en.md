Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 58 elements and 19 relationships.
Title: SharePoint Role-Based Access

Elements:
E1. Label "SharePoint Permission Levels HRSB EX Onboarding"
E2. Label "Diagram Audience: HRSB WG Diagram Purpose: A visual depiction of SharePoint Permissions."
E3. Label "DRAFT"
E4. CourseOfAction "Keep SharePoint Access and Permissions Up-To-Date (Course of Action)"
E5. Label "v0.1.20210817"
E6. BusinessRole "ESDC User"
E7. BusinessRole "New Employee (Business Role)"
E8. Grouping "SharePoint (365) Online Groups (Grouping)"
E9. Driver "TBS Directive on Recordkeeping (Driver)"
E10. Driver "Directive on Open Government (Driver)"
E11. BusinessRole "On Boarded EX (Business Role)" (inside E7)
E12. Grouping "SharePoint 2010 Permission Levels (Grouping)" (inside E8)
E13. BusinessRole "Design (SharePoint Permission) (Business Role)" (inside E12)
E14. BusinessRole "Read (SharePoint Permission) (Business Role)" (inside E12)
E15. Driver "TBS Directive on IM Roles & Responsibilities (Driver)"
E16. BusinessRole "Departmental SharePoint Site Administration and Support (Business Role)"
E17. Driver "Stewardship of Information (Driver)"
E18. BusinessRole "Full Control (SharePoint Permission) (Business Role)"
E19. BusinessRole "EX Pre-Onboarding (Business Role)" (inside E7)
E20. BusinessRole "Limited Access (SharePoint Permission) (Business Role)" (inside E12)
E21. BusinessRole "Contribute (SharePoint Permission) (Business Role)" (inside E12)
E22. Driver "ESDC Data Loss Prevention (Driver)"
E23. Driver "Library and Archives Canada Act (Driver)"
E24. BusinessObject "SharePoint Online Learning Essentials (Business Object)"
E25. BusinessCollaboration "HR Practitioners (Business Collaboration)"
E26. BusinessRole "View Web Analytics Data (SharePoint Permission) (Business Role)" (inside E12)
E27. Principle "No User Should Have Full Control Permissions (Principle)"
E28. BusinessRole "DesignerPlus (SharePoint Permission) (Business Role)" (inside E12)
E29. BusinessRole "HR EX Content Steward (Business Role)" (inside E25)
E30. BusinessObject "Resource Centre Frequently Asked Questions (FAQs) (Business Object)"
E31. BusinessRole "Everyone EXCEPT External Users (SharePoint Group) (Business Role)" (inside E8)
E32. BusinessRole "ALL Users (includes PUBLIC) (SharePoint Group) (Business Role)" (inside E8)
E33. Grouping "SharePoint Online Roles (From Migration Page) (Grouping)"
E34. BusinessRole "SharePoint Migration Project Team (SharePoint Role) (Business Role)" (inside E33)
E35. BusinessRole "IM Lead (SharePoint Role) (Business Role)" (inside E33)
E36. BusinessRole "Site Owner (SharePoint Role) (Business Role)" (inside E33)
E37. Principle "Manage & Reuse Data Strategically, Responsibly"
E38. BusinessRole "Site Designer (SharePoint Role) (Business Role)" (inside E33)
E39. BusinessRole "Business Analyst (SharePoint Role) (Business Role)" (inside E33)
E40. BusinessRole "Technical Consultant (SharePoint Role) (Business Role)" (inside E33)
E41. Label "NOTE: Users with DesignPlus permission are able to add others to the same permission group ("HRSB_EX_Design")."
E42. Principle "Use & Share Data Openly, Ethically, Securely"
E43. Grouping "SharePoint 2010 High-Level Roles (From SharePoint 2010 Support Team) (Grouping)"
E44. BusinessRole "OWNER (High Level SharePoint Role) (Business Role)" (inside E43)
E45. BusinessRole "MEMBER (High Level SharePoint Role) (Business Role)" (inside E43)
E46. BusinessRole "VISITOR (High Level SharePoint Role) (Business Role)" (inside E43)
E47. BusinessRole "HRSB Director (Business Role)"
E48. BusinessRole "HRSB IM Lead (Business Role)"
E49. BusinessRole "HRSB Broker (Business Role)"
E50. Grouping "Information Management Lifecycle (Grouping)"
E51. ApplicationService "Information Management Office Portal (Application Service)"
E52. BusinessProcess "IM Planning (Business Process)" (inside E50)
E53. BusinessProcess "Collection, Creation, Receipt and Capture (Business Process)" (inside E50)
E54. BusinessProcess "Organization (Business Process)" (inside E50)
E55. BusinessProcess "Use and Dissemination (Business Process)" (inside E50)
E56. BusinessProcess "Maintenance, Protection and Preservation (Business Process)" (inside E50)
E57. BusinessProcess "Disposition (Business Process)" (inside E50)
E58. BusinessProcess "Evalutation (Business Process)" (inside E50)

Relationships:
R1. Association from E25 to E21
R2. Association from E29 to E28
R3. Association from E16 to E18
R4. Serving from E48 to E47
R5. Serving from E51 to E48
R6. Flow from E52 to E53
R7. Flow from E53 to E54
R8. Flow from E54 to E55
R9. Flow from E55 to E56
R10. Flow from E56 to E57
R11. Flow from E57 to E58
R12. Association from E6 to E31
R13. Realization from E8 to E42
R14. Realization from E8 to E37
R15. Composition from E12 to E18
R16. Association from E27 to E18
R17. Serving from E49 to E48
R18. Association from E19 to E32
R19. Association from E11 to E14
