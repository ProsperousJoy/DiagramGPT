Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 22 relationships.
Title: Application architecture_new_1

Elements:
E1. Container "Production center"
E2. Container "Distribution center"
E3. ApplicationComponent "Shipping application" (inside E1)
E4. ApplicationComponent "Invoicing (Distributors)" (inside E1)
E5. ApplicationComponent "DC Shipping application" (inside E2)
E6. ApplicationComponent "Financial application" (inside E2)
E7. ApplicationComponent "Invoicing application" (inside E2)
E8. ApplicationComponent "EAI bus"
E9. ApplicationComponent "ERP application" (inside E1)
E10. ApplicationComponent "Distributors management" (inside E1)
E11. Container "HQ"
E12. ApplicationComponent "CRM system" (inside E11)
E13. ApplicationComponent "Financial application HQ" (inside E11)
E14. ApplicationComponent "Production scheduliing" (inside E1)
E15. ApplicationComponent "Customer order monitoring application" (inside E11)

Relationships:
R1. Flow from E9 to E14
R2. Flow from E9 to E8
R3. Flow from E10 to E8
R4. Flow from E3 to E8
R5. Flow from E4 to E8
R6. Flow from E14 to E9
R7. Flow from E13 to E8
R8. Flow from E12 to E8
R9. Flow from E15 to E8
R10. Flow from E5 to E8
R11. Flow from E7 to E8
R12. Flow from E6 to E8
R13. Flow from E8 to E12
R14. Flow from E8 to E9
R15. Flow from E8 to E15
R16. Flow from E8 to E13
R17. Flow from E8 to E5
R18. Flow from E8 to E7
R19. Flow from E8 to E10
R20. Flow from E8 to E3
R21. Flow from E8 to E6
R22. Flow from E8 to E4
