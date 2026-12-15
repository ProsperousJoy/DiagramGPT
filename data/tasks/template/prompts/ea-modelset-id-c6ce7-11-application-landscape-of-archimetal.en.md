Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 21 elements and 25 relationships.
Title: 11 Application Landscape of ArchiMetal

Elements:
E1. Location "Production Center"
E2. Location "Distribution Center"
E3. ApplicationComponent "Invoicing (Distributors)" (inside E1)
E4. ApplicationComponent "Distributors Management" (inside E1)
E5. ApplicationComponent "DC Order Management" (inside E1)
E6. ApplicationComponent "Order Management Application" (inside E2)
E7. ApplicationComponent "Customer Data Management Application" (inside E2)
E8. ApplicationComponent "EAI Bus"
E9. ApplicationComponent "ERP" (inside E1)
E10. ApplicationComponent "Shipping Application (DC)" (inside E2)
E11. ApplicationComponent "Financial Application" (inside E2)
E12. ApplicationComponent "Invoicing Application" (inside E2)
E13. ApplicationComponent "Materials Management" (inside E9)
E14. ApplicationComponent "Inventory" (inside E9)
E15. ApplicationComponent "Shipping Application (PC)" (inside E1)
E16. ApplicationComponent "Production Plannibg" (inside E9)
E17. ApplicationComponent "Financial" (inside E9)
E18. Location "HQ"
E19. ApplicationComponent "Financial Application (HQ)" (inside E18)
E20. ApplicationComponent "Production Scherduling" (inside E1)
E21. Label "test view"

Relationships:
R1. Flow from E6 to E8
R2. Flow from E7 to E8
R3. Flow from E10 to E8
R4. Flow from E11 to E8
R5. Flow from E12 to E8
R6. Flow from E19 to E8
R7. Flow from E3 to E8
R8. Flow from E4 to E8
R9. Flow from E5 to E8
R10. Flow from E15 to E8
R11. Flow from E9 to E8
R12. Flow from E9 to E20
R13. Flow from E20 to E9
R14. Flow from E8 to E3
R15. Flow from E8 to E4
R16. Flow from E8 to E5
R17. Flow from E8 to E6
R18. Flow from E8 to E7
R19. Flow from E8 to E15
R20. Flow from E8 to E9
R21. Flow from E8 to E12
R22. Flow from E8 to E11
R23. Flow from E8 to E10
R24. Flow from E8 to E19
R25. Line from E21 to E1
