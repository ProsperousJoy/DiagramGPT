Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 66 elements and 29 relationships.
Title: SharePoint Role Based Access (Migration)

Elements:
E1. Label "NOT ENDORSED"
E2. Label "Diagram Audience: EA Team (SAS, ESA, IA) Diagram Purpose: For discussion purposes only (e.g. HOW we use M365 / SharePoint)"
E3. BusinessRole "ESDC User"
E4. BusinessRole "SAS SharePoint Content Curator (Business Role)"
E5. Label "SharePoint Permission Levels"
E6. Grouping "SharePoint (365) Online Groups (Grouping)"
E7. Grouping "SharePoint Online (365) SAS Custom Groups (Grouping)"
E8. Label "v0.1.20210908"
E9. Grouping "SharePoint 2010 Permission Levels (Grouping)" (inside E6)
E10. BusinessRole "Design (SharePoint Permission) (Business Role)" (inside E9)
E11. BusinessRole "Read (SharePoint Permission) (Business Role)" (inside E9)
E12. BusinessRole ""SAS_Contributors" (Custom SharePoint Group) (Business Role)" (inside E7)
E13. BusinessCollaboration "Enterprise Architecture Practitioners"
E14. CourseOfAction "Keep SharePoint Access and Permissions Up-To-Date (Course of Action)"
E15. BusinessRole "Departmental SharePoint Site Administration and Support (Business Role)"
E16. BusinessRole "Full Control [NOT AVAILABLE] (SharePoint Permission) (Business Role)"
E17. BusinessRole "Enterprise Architect" (inside E13)
E18. BusinessRole "Application Architect" (inside E13)
E19. BusinessRole "Limited Access [DEFAULT] (SharePoint Permission) (Business Role)" (inside E9)
E20. BusinessRole "Contribute (SharePoint Permission) (Business Role)" (inside E9)
E21. BusinessRole ""SAS_DesignerPlus" (Custom SharePoint Group) (Business Role)" (inside E7)
E22. BusinessRole "Technology Architect" (inside E13)
E23. Assessment "SAS SharePoint 2010 Migration Report (Assessment)"
E24. BusinessRole "Business Architect" (inside E13)
E25. BusinessObject "SharePoint Online Learning Essentials (Business Object)"
E26. BusinessRole "View Web Site Statistics (SharePoint Permission) (Business Role)" (inside E9)
E27. Principle "No User Should Have Full Control Permissions (Principle)"
E28. BusinessRole "DesignerPlus (SharePoint Permission) (Business Role)" (inside E9)
E29. BusinessRole ""SAS_Owners" (Custom SharePoint Group) (Business Role)" (inside E7)
E30. BusinessRole "Information Architect" (inside E13)
E31. BusinessRole "Security Architect" (inside E13)
E32. BusinessObject "Resource Centre Frequently Asked Questions (FAQs) (Business Object)"
E33. BusinessRole "NOT ACTIVE: ALL Users (includes PUBLIC) (SharePoint Group) (Business Role)" (inside E6)
E34. BusinessRole "Everyone EXCEPT External Users (DOMAIN Group) (Business Role)" (inside E6)
E35. Grouping "SharePoint Online Roles (From Migration Page) (Grouping)"
E36. BusinessRole "SharePoint Migration Project Team (SharePoint Role) (Business Role)" (inside E35)
E37. BusinessRole "IM Lead (SharePoint Role) (Business Role)" (inside E35)
E38. BusinessRole "Site Owner (SharePoint Role) (Business Role)" (inside E35)
E39. Principle "Manage & Reuse Data Strategically, Responsibly"
E40. Label "NOTE: Users with DesignPlus permission are able to add others to the same permission group ("SAS_Design")."
E41. BusinessRole "Site Designer (SharePoint Role) (Business Role)" (inside E35)
E42. BusinessRole "Business Analyst (SharePoint Role) (Business Role)" (inside E35)
E43. BusinessRole "Technical Consultant (SharePoint Role) (Business Role)" (inside E35)
E44. Principle "Use & Share Data Openly, Ethically, Securely"
E45. Grouping "SharePoint 2010 High-Level Roles (From SharePoint 2010 Support Team) (Grouping)"
E46. BusinessRole "OWNER (High Level SharePoint Role) (Business Role)" (inside E45)
E47. BusinessRole "MEMBER (High Level SharePoint Role) (Business Role)" (inside E45)
E48. BusinessRole "VISITOR (High Level SharePoint Role) (Business Role)" (inside E45)
E49. BusinessActor "Joanne Mayhew (Business Actor)"
E50. BusinessRole "IITB IM Lead (Business Role)"
E51. BusinessActor "Kristin Robertson (Business Actor)"
E52. BusinessActor "Marie-Claire Simard (Business Actor)"
E53. Grouping "Information Management Lifecycle (Grouping)"
E54. BusinessActor "Business Actor" (inside E52)
E55. BusinessRole "IITB IM Director (Business Role)"
E56. BusinessProcess "IM Planning (Business Process)" (inside E53)
E57. BusinessProcess "Collection, Creation, Receipt and Capture (Business Process)" (inside E53)
E58. BusinessProcess "Organization (Business Process)" (inside E53)
E59. BusinessProcess "Use and Dissemination (Business Process)" (inside E53)
E60. BusinessActor "Melissa Cyr (Business Actor)"
E61. ApplicationService "Information Management Office Portal (Application Service)"
E62. BusinessActor "Stephen Bisang (Business Actor)"
E63. BusinessProcess "Maintenance, Protection and Preservation (Business Process)" (inside E53)
E64. BusinessProcess "Disposition (Business Process)" (inside E53)
E65. BusinessProcess "Evalutation (Business Process)" (inside E53)
E66. BusinessActor "Meredith McNaughton (Business Actor)"

Relationships:
R1. Association from E17 to E21 "Some EA's"
R2. Specialization from E17 to E4
R3. Association from E17 to E12 "Basic Permission"
R4. Association from E30 to E20 "CDO Contributors"
R5. Association from E22 to E20 "TechArch_Contributors"
R6. Association from E15 to E16
R7. Serving from E50 to E55
R8. Assignment from E49 to E55
R9. Assignment from E51 to E50
R10. Assignment from E52 to E50
R11. Assignment from E66 to E50
R12. Assignment from E60 to E50
R13. Assignment from E62 to E50
R14. Serving from E61 to E50
R15. Flow from E56 to E57
R16. Flow from E57 to E58
R17. Flow from E58 to E59
R18. Flow from E59 to E63
R19. Flow from E63 to E64
R20. Flow from E64 to E65
R21. Association from E3 to E34
R22. Realization from E6 to E39
R23. Realization from E6 to E44
R24. Composition from E9 to E16
R25. Specialization from E10 to E12
R26. Specialization from E20 to E12
R27. Specialization from E28 to E21
R28. Association from E27 to E16
R29. Realization from E4 to E14
