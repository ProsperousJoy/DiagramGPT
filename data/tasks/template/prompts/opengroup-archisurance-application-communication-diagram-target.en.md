Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 19 relationships.
Title: Application Communication Diagram (Target)

Elements:
E1. Grouping "Front Office"
E2. ApplicationComponent "Web Portal" (inside E1)
E3. ApplicationComponent "Call Center Application" (inside E1)
E4. ApplicationComponent "General CRM System" (inside E1)
E5. Grouping "Back Office"
E6. ApplicationComponent "ArchiSurance Back Office Suite" (inside E5)
E7. ApplicationComponent "Data Warehousing Solution" (inside E5)
E8. ApplicationComponent "AUTO-U" (inside E6)
E9. ApplicationComponent "P-ADMIN" (inside E6)
E10. ApplicationComponent "VERSA-CLAIM" (inside E6)
E11. ApplicationComponent "P-CONFIG" (inside E6)
E12. ApplicationComponent "BRIMS" (inside E6)
E13. Grouping "Shared Service Center"
E14. ApplicationComponent "Document Management System" (inside E13)

Relationships:
R1. Flow from E7 to E6
R2. Flow from E6 to E7
R3. Flow from E6 to E4 "customer data"
R4. Flow from E6 to E14 "document data"
R5. Flow from E9 to E8
R6. Flow from E9 to E10
R7. Flow from E8 to E9
R8. Serving from E11 to E8
R9. Serving from E11 to E9
R10. Serving from E11 to E10
R11. Serving from E12 to E8
R12. Serving from E12 to E10
R13. Serving from E12 to E11
R14. Serving from E12 to E9
R15. Flow from E14 to E6
R16. Flow from E4 to E2 "CRM data"
R17. Flow from E4 to E3
R18. Flow from E3 to E2 "call report"
R19. Flow from E3 to E4 "call report"
