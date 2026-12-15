Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 19 relationships.
Title: Project Context Diagram

Elements:
E1. ApplicationComponent "Data Warehousing Solution"
E2. ApplicationComponent "ArchiSurance Back Office Suite"
E3. ApplicationComponent "Home & Away Financial Application"
E4. ApplicationComponent "Auto Insurance Application"
E5. ApplicationComponent "Legal Expense Back Office System"
E6. ApplicationComponent "Legal Expense CRM System"
E7. ApplicationComponent "General CRM System"
E8. ApplicationComponent "Call Center Application"
E9. Device "ArchiSurance Back-Up Server Cluster"
E10. Device "Auto General-Purpose Server"
E11. Device "Legal Expense General-Purpose Server"
E12. Device "ArchiSurance General-Purpose Server Cluster"
E13. Device "FO General-Purpose Server"
E14. Node "Data Acquisition Gateway"
E15. WorkPackage "Project: Data Warehousing and BI"
E16. WorkPackage "Project: Back Office System Integration"
E17. WorkPackage "Project: CRM System Integration"
E18. WorkPackage "Work package: Software Modification" (inside E16)
E19. WorkPackage "Work package: Hardware Upgrade" (inside E16)
E20. WorkPackage "Work package: Phasing Out Legacy" (inside E16)

Relationships:
R1. Realization from E10 to E4
R2. Realization from E12 to E3
R3. Realization from E12 to E1
R4. Realization from E11 to E5
R5. Realization from E13 to E7
R6. Realization from E13 to E6
R7. Realization from E13 to E8
R8. Realization from E20 to E3
R9. Realization from E20 to E10
R10. Realization from E20 to E4
R11. Realization from E20 to E11
R12. Realization from E20 to E5
R13. Realization from E18 to E2
R14. Realization from E19 to E9
R15. Realization from E19 to E12
R16. Realization from E17 to E6
R17. Realization from E17 to E7
R18. Realization from E15 to E14
R19. Realization from E15 to E1
