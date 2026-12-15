Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 19 relationships.
Title: Application Communication Diagram (Baseline)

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
E11. Grouping "Shared Service Center"
E12. ApplicationComponent "Document Management System" (inside E11)

Relationships:
R1. Flow from E7 to E8
R2. Flow from E10 to E3 "customer data"
R3. Flow from E10 to E12
R4. Flow from E9 to E5 "customer data"
R5. Flow from E9 to E12
R6. Flow from E8 to E7
R7. Flow from E8 to E5
R8. Flow from E8 to E12
R9. Flow from E12 to E7 "document data"
R10. Flow from E12 to E8 "document data"
R11. Flow from E12 to E9 "document data"
R12. Flow from E12 to E10 "document data"
R13. Flow from E3 to E2
R14. Flow from E3 to E4
R15. Flow from E5 to E2 "CRM data"
R16. Flow from E5 to E4
R17. Flow from E4 to E3
R18. Flow from E4 to E2 "call report"
R19. Flow from E4 to E5 "call report"
