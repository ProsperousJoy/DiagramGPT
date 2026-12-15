Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 25 relationships.
Title: Application Communication Diagram (Gap analysis)

Elements:
E1. Grouping "Front Office"
E2. ApplicationComponent "Web Portal" (inside E1)
E3. ApplicationComponent "Legal Expense CRM System" (inside E1)
E4. ApplicationComponent "Call Center Application" (inside E1)
E5. ApplicationComponent "General CRM System" (inside E1)
E6. Grouping "Back Office"
E7. ApplicationComponent "Home & Away Financial Application" (inside E6)
E8. ApplicationComponent "Home & Away Policy Administration" (inside E6)
E9. ApplicationComponent "Auto Insurance Application" (inside E6)
E10. ApplicationComponent "Legal Expense Back Office System" (inside E6)
E11. ApplicationComponent "ArchiSurance Back Office Suite" (inside E6)
E12. ApplicationComponent "Data Warehousing Solution" (inside E6)
E13. Grouping "Shared Service Center"
E14. ApplicationComponent "Document Management System" (inside E13)

Relationships:
R1. Flow from E5 to E4
R2. Flow from E5 to E2 "CRM data"
R3. Flow from E4 to E5 "call report"
R4. Flow from E4 to E3
R5. Flow from E4 to E2 "call report"
R6. Flow from E3 to E4
R7. Flow from E3 to E2
R8. Flow from E7 to E8
R9. Flow from E8 to E7
R10. Flow from E8 to E5
R11. Flow from E8 to E14
R12. Flow from E9 to E5 "customer data"
R13. Flow from E9 to E14
R14. Flow from E10 to E3 "customer data"
R15. Flow from E10 to E14
R16. Flow from E10 to E5
R17. Flow from E11 to E12
R18. Flow from E11 to E5 "customer data"
R19. Flow from E11 to E14 "document data"
R20. Flow from E12 to E11
R21. Flow from E14 to E7 "document data"
R22. Flow from E14 to E8 "document data"
R23. Flow from E14 to E9 "document data"
R24. Flow from E14 to E10 "document data"
R25. Flow from E14 to E11
