Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 19 hubungan.
Judul: Project Context Diagram

Elemen:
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
E18. WorkPackage "Work package: Software Modification" (di dalam E16)
E19. WorkPackage "Work package: Hardware Upgrade" (di dalam E16)
E20. WorkPackage "Work package: Phasing Out Legacy" (di dalam E16)

Hubungan:
R1. Realization dari E10 ke E4
R2. Realization dari E12 ke E3
R3. Realization dari E12 ke E1
R4. Realization dari E11 ke E5
R5. Realization dari E13 ke E7
R6. Realization dari E13 ke E6
R7. Realization dari E13 ke E8
R8. Realization dari E20 ke E3
R9. Realization dari E20 ke E10
R10. Realization dari E20 ke E4
R11. Realization dari E20 ke E11
R12. Realization dari E20 ke E5
R13. Realization dari E18 ke E2
R14. Realization dari E19 ke E9
R15. Realization dari E19 ke E12
R16. Realization dari E17 ke E6
R17. Realization dari E17 ke E7
R18. Realization dari E15 ke E14
R19. Realization dari E15 ke E1
