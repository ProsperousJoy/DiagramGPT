Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 22 relationships.
Title: Process customer order_new_IT

Elements:
E1. BusinessProcess "Process customer order"
E2. BusinessEvent "Customer order registered"
E3. BusinessActor "Production center"
E4. BusinessProcess "Check availability" (inside E1)
E5. BusinessProcess "Create production order" (inside E1)
E6. BusinessProcess "Create shipping order" (inside E1)
E7. BusinessProcess "Update customer order" (inside E1)
E8. ApplicationService "Product availability consultation"
E9. ApplicationService "Customer order administration service"
E10. ApplicationService "Production order creation service"
E11. ApplicationService "Shipping order creation service"
E12. ApplicationComponent "ERP application"
E13. ApplicationComponent "CRM system"
E14. ApplicationComponent "EAI bus"
E15. ApplicationComponent "Distributors management"
E16. ApplicationComponent "DC Shipping application"

Relationships:
R1. Flow from E13 to E14
R2. Realization from E13 to E9
R3. Serving from E10 to E5
R4. Flow from E16 to E14
R5. Serving from E11 to E6
R6. Serving from E8 to E4
R7. Serving from E9 to E5
R8. Serving from E9 to E7
R9. Realization from E12 to E8
R10. Realization from E12 to E10
R11. Flow from E12 to E14
R12. Triggering from E2 to E1
R13. Flow from E15 to E14
R14. Triggering from E4 to E5
R15. Triggering from E6 to E7
R16. Triggering from E5 to E6
R17. Realization from E14 to E11
R18. Flow from E14 to E13
R19. Flow from E14 to E12
R20. Flow from E14 to E16
R21. Flow from E14 to E15
R22. Assignment from E3 to E1
