Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 66 elemen dan 29 hubungan.
Judul: SharePoint Role Based Access (Migration)

Elemen:
E1. Label "NOT ENDORSED"
E2. Label "Diagram Audience: EA Team (SAS, ESA, IA) Diagram Purpose: For discussion purposes only (e.g. HOW we use M365 / SharePoint)"
E3. BusinessRole "ESDC User"
E4. BusinessRole "SAS SharePoint Content Curator (Business Role)"
E5. Label "SharePoint Permission Levels"
E6. Grouping "SharePoint (365) Online Groups (Grouping)"
E7. Grouping "SharePoint Online (365) SAS Custom Groups (Grouping)"
E8. Label "v0.1.20210908"
E9. Grouping "SharePoint 2010 Permission Levels (Grouping)" (di dalam E6)
E10. BusinessRole "Design (SharePoint Permission) (Business Role)" (di dalam E9)
E11. BusinessRole "Read (SharePoint Permission) (Business Role)" (di dalam E9)
E12. BusinessRole ""SAS_Contributors" (Custom SharePoint Group) (Business Role)" (di dalam E7)
E13. BusinessCollaboration "Enterprise Architecture Practitioners"
E14. CourseOfAction "Keep SharePoint Access and Permissions Up-To-Date (Course of Action)"
E15. BusinessRole "Departmental SharePoint Site Administration and Support (Business Role)"
E16. BusinessRole "Full Control [NOT AVAILABLE] (SharePoint Permission) (Business Role)"
E17. BusinessRole "Enterprise Architect" (di dalam E13)
E18. BusinessRole "Application Architect" (di dalam E13)
E19. BusinessRole "Limited Access [DEFAULT] (SharePoint Permission) (Business Role)" (di dalam E9)
E20. BusinessRole "Contribute (SharePoint Permission) (Business Role)" (di dalam E9)
E21. BusinessRole ""SAS_DesignerPlus" (Custom SharePoint Group) (Business Role)" (di dalam E7)
E22. BusinessRole "Technology Architect" (di dalam E13)
E23. Assessment "SAS SharePoint 2010 Migration Report (Assessment)"
E24. BusinessRole "Business Architect" (di dalam E13)
E25. BusinessObject "SharePoint Online Learning Essentials (Business Object)"
E26. BusinessRole "View Web Site Statistics (SharePoint Permission) (Business Role)" (di dalam E9)
E27. Principle "No User Should Have Full Control Permissions (Principle)"
E28. BusinessRole "DesignerPlus (SharePoint Permission) (Business Role)" (di dalam E9)
E29. BusinessRole ""SAS_Owners" (Custom SharePoint Group) (Business Role)" (di dalam E7)
E30. BusinessRole "Information Architect" (di dalam E13)
E31. BusinessRole "Security Architect" (di dalam E13)
E32. BusinessObject "Resource Centre Frequently Asked Questions (FAQs) (Business Object)"
E33. BusinessRole "NOT ACTIVE: ALL Users (includes PUBLIC) (SharePoint Group) (Business Role)" (di dalam E6)
E34. BusinessRole "Everyone EXCEPT External Users (DOMAIN Group) (Business Role)" (di dalam E6)
E35. Grouping "SharePoint Online Roles (From Migration Page) (Grouping)"
E36. BusinessRole "SharePoint Migration Project Team (SharePoint Role) (Business Role)" (di dalam E35)
E37. BusinessRole "IM Lead (SharePoint Role) (Business Role)" (di dalam E35)
E38. BusinessRole "Site Owner (SharePoint Role) (Business Role)" (di dalam E35)
E39. Principle "Manage & Reuse Data Strategically, Responsibly"
E40. Label "NOTE: Users with DesignPlus permission are able to add others to the same permission group ("SAS_Design")."
E41. BusinessRole "Site Designer (SharePoint Role) (Business Role)" (di dalam E35)
E42. BusinessRole "Business Analyst (SharePoint Role) (Business Role)" (di dalam E35)
E43. BusinessRole "Technical Consultant (SharePoint Role) (Business Role)" (di dalam E35)
E44. Principle "Use & Share Data Openly, Ethically, Securely"
E45. Grouping "SharePoint 2010 High-Level Roles (From SharePoint 2010 Support Team) (Grouping)"
E46. BusinessRole "OWNER (High Level SharePoint Role) (Business Role)" (di dalam E45)
E47. BusinessRole "MEMBER (High Level SharePoint Role) (Business Role)" (di dalam E45)
E48. BusinessRole "VISITOR (High Level SharePoint Role) (Business Role)" (di dalam E45)
E49. BusinessActor "Joanne Mayhew (Business Actor)"
E50. BusinessRole "IITB IM Lead (Business Role)"
E51. BusinessActor "Kristin Robertson (Business Actor)"
E52. BusinessActor "Marie-Claire Simard (Business Actor)"
E53. Grouping "Information Management Lifecycle (Grouping)"
E54. BusinessActor "Business Actor" (di dalam E52)
E55. BusinessRole "IITB IM Director (Business Role)"
E56. BusinessProcess "IM Planning (Business Process)" (di dalam E53)
E57. BusinessProcess "Collection, Creation, Receipt and Capture (Business Process)" (di dalam E53)
E58. BusinessProcess "Organization (Business Process)" (di dalam E53)
E59. BusinessProcess "Use and Dissemination (Business Process)" (di dalam E53)
E60. BusinessActor "Melissa Cyr (Business Actor)"
E61. ApplicationService "Information Management Office Portal (Application Service)"
E62. BusinessActor "Stephen Bisang (Business Actor)"
E63. BusinessProcess "Maintenance, Protection and Preservation (Business Process)" (di dalam E53)
E64. BusinessProcess "Disposition (Business Process)" (di dalam E53)
E65. BusinessProcess "Evalutation (Business Process)" (di dalam E53)
E66. BusinessActor "Meredith McNaughton (Business Actor)"

Hubungan:
R1. Association dari E17 ke E21 "Some EA's"
R2. Specialization dari E17 ke E4
R3. Association dari E17 ke E12 "Basic Permission"
R4. Association dari E30 ke E20 "CDO Contributors"
R5. Association dari E22 ke E20 "TechArch_Contributors"
R6. Association dari E15 ke E16
R7. Serving dari E50 ke E55
R8. Assignment dari E49 ke E55
R9. Assignment dari E51 ke E50
R10. Assignment dari E52 ke E50
R11. Assignment dari E66 ke E50
R12. Assignment dari E60 ke E50
R13. Assignment dari E62 ke E50
R14. Serving dari E61 ke E50
R15. Flow dari E56 ke E57
R16. Flow dari E57 ke E58
R17. Flow dari E58 ke E59
R18. Flow dari E59 ke E63
R19. Flow dari E63 ke E64
R20. Flow dari E64 ke E65
R21. Association dari E3 ke E34
R22. Realization dari E6 ke E39
R23. Realization dari E6 ke E44
R24. Composition dari E9 ke E16
R25. Specialization dari E10 ke E12
R26. Specialization dari E20 ke E12
R27. Specialization dari E28 ke E21
R28. Association dari E27 ke E16
R29. Realization dari E4 ke E14
