Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 58 elemen dan 19 hubungan.
Judul: SharePoint Role-Based Access

Elemen:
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
E11. BusinessRole "On Boarded EX (Business Role)" (di dalam E7)
E12. Grouping "SharePoint 2010 Permission Levels (Grouping)" (di dalam E8)
E13. BusinessRole "Design (SharePoint Permission) (Business Role)" (di dalam E12)
E14. BusinessRole "Read (SharePoint Permission) (Business Role)" (di dalam E12)
E15. Driver "TBS Directive on IM Roles & Responsibilities (Driver)"
E16. BusinessRole "Departmental SharePoint Site Administration and Support (Business Role)"
E17. Driver "Stewardship of Information (Driver)"
E18. BusinessRole "Full Control (SharePoint Permission) (Business Role)"
E19. BusinessRole "EX Pre-Onboarding (Business Role)" (di dalam E7)
E20. BusinessRole "Limited Access (SharePoint Permission) (Business Role)" (di dalam E12)
E21. BusinessRole "Contribute (SharePoint Permission) (Business Role)" (di dalam E12)
E22. Driver "ESDC Data Loss Prevention (Driver)"
E23. Driver "Library and Archives Canada Act (Driver)"
E24. BusinessObject "SharePoint Online Learning Essentials (Business Object)"
E25. BusinessCollaboration "HR Practitioners (Business Collaboration)"
E26. BusinessRole "View Web Analytics Data (SharePoint Permission) (Business Role)" (di dalam E12)
E27. Principle "No User Should Have Full Control Permissions (Principle)"
E28. BusinessRole "DesignerPlus (SharePoint Permission) (Business Role)" (di dalam E12)
E29. BusinessRole "HR EX Content Steward (Business Role)" (di dalam E25)
E30. BusinessObject "Resource Centre Frequently Asked Questions (FAQs) (Business Object)"
E31. BusinessRole "Everyone EXCEPT External Users (SharePoint Group) (Business Role)" (di dalam E8)
E32. BusinessRole "ALL Users (includes PUBLIC) (SharePoint Group) (Business Role)" (di dalam E8)
E33. Grouping "SharePoint Online Roles (From Migration Page) (Grouping)"
E34. BusinessRole "SharePoint Migration Project Team (SharePoint Role) (Business Role)" (di dalam E33)
E35. BusinessRole "IM Lead (SharePoint Role) (Business Role)" (di dalam E33)
E36. BusinessRole "Site Owner (SharePoint Role) (Business Role)" (di dalam E33)
E37. Principle "Manage & Reuse Data Strategically, Responsibly"
E38. BusinessRole "Site Designer (SharePoint Role) (Business Role)" (di dalam E33)
E39. BusinessRole "Business Analyst (SharePoint Role) (Business Role)" (di dalam E33)
E40. BusinessRole "Technical Consultant (SharePoint Role) (Business Role)" (di dalam E33)
E41. Label "NOTE: Users with DesignPlus permission are able to add others to the same permission group ("HRSB_EX_Design")."
E42. Principle "Use & Share Data Openly, Ethically, Securely"
E43. Grouping "SharePoint 2010 High-Level Roles (From SharePoint 2010 Support Team) (Grouping)"
E44. BusinessRole "OWNER (High Level SharePoint Role) (Business Role)" (di dalam E43)
E45. BusinessRole "MEMBER (High Level SharePoint Role) (Business Role)" (di dalam E43)
E46. BusinessRole "VISITOR (High Level SharePoint Role) (Business Role)" (di dalam E43)
E47. BusinessRole "HRSB Director (Business Role)"
E48. BusinessRole "HRSB IM Lead (Business Role)"
E49. BusinessRole "HRSB Broker (Business Role)"
E50. Grouping "Information Management Lifecycle (Grouping)"
E51. ApplicationService "Information Management Office Portal (Application Service)"
E52. BusinessProcess "IM Planning (Business Process)" (di dalam E50)
E53. BusinessProcess "Collection, Creation, Receipt and Capture (Business Process)" (di dalam E50)
E54. BusinessProcess "Organization (Business Process)" (di dalam E50)
E55. BusinessProcess "Use and Dissemination (Business Process)" (di dalam E50)
E56. BusinessProcess "Maintenance, Protection and Preservation (Business Process)" (di dalam E50)
E57. BusinessProcess "Disposition (Business Process)" (di dalam E50)
E58. BusinessProcess "Evalutation (Business Process)" (di dalam E50)

Hubungan:
R1. Association dari E25 ke E21
R2. Association dari E29 ke E28
R3. Association dari E16 ke E18
R4. Serving dari E48 ke E47
R5. Serving dari E51 ke E48
R6. Flow dari E52 ke E53
R7. Flow dari E53 ke E54
R8. Flow dari E54 ke E55
R9. Flow dari E55 ke E56
R10. Flow dari E56 ke E57
R11. Flow dari E57 ke E58
R12. Association dari E6 ke E31
R13. Realization dari E8 ke E42
R14. Realization dari E8 ke E37
R15. Composition dari E12 ke E18
R16. Association dari E27 ke E18
R17. Serving dari E49 ke E48
R18. Association dari E19 ke E32
R19. Association dari E11 ke E14
