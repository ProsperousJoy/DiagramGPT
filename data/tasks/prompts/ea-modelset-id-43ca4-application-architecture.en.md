Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 22 relationships.
Title: Application Architecture

Elements:
E1. Container "Production center"
E2. Container "Distribution center"
E3. ApplicationComponent "Invoicing (Distributors)" (inside E1)
E4. ApplicationComponent "Distributors management" (inside E1)
E5. ApplicationComponent "DC order management" (inside E1)
E6. ApplicationComponent "Order management application" (inside E2)
E7. ApplicationComponent "Customer data management application" (inside E2)
E8. ApplicationComponent "EAI bus"
E9. ApplicationComponent "ERP" (inside E1)
E10. ApplicationComponent "Shipping application" (inside E2)
E11. ApplicationComponent "Financial application" (inside E2)
E12. ApplicationComponent "Invoicing application" (inside E2)
E13. ApplicationComponent "Inventory" (inside E9)
E14. ApplicationComponent "Materials management" (inside E9)
E15. ApplicationComponent "Shipping application" (inside E1)
E16. ApplicationComponent "Production planning" (inside E9)
E17. ApplicationComponent "Financial" (inside E9)
E18. Container "HQ"
E19. ApplicationComponent "Financial application HQ" (inside E18)
E20. ApplicationComponent "Production scheduliing" (inside E1)

Relationships:
R1. Flow from E7 to E8
R2. Flow from E12 to E8
R3. Flow from E11 to E8
R4. Flow from E6 to E8
R5. Flow from E4 to E8
R6. Flow from E15 to E8
R7. Flow from E3 to E8
R8. Flow from E5 to E8
R9. Flow from E9 to E8
R10. Flow from E9 to E20
R11. Flow from E20 to E9
R12. Flow from E19 to E8
R13. Flow from E8 to E15
R14. Flow from E8 to E4
R15. Flow from E8 to E3
R16. Flow from E8 to E12
R17. Flow from E8 to E11
R18. Flow from E8 to E19
R19. Flow from E8 to E7
R20. Flow from E8 to E6
R21. Flow from E8 to E9
R22. Flow from E8 to E5
