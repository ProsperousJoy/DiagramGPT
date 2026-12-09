Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 21 relationships.
Title: Process DCorders_IT

Elements:
E1. BusinessProcess "Process DC order"
E2. BusinessProcess "Register DC order" (inside E1)
E3. BusinessProcess "Check availability" (inside E1)
E4. BusinessProcess "Create production order" (inside E1)
E5. BusinessProcess "Create shipping order" (inside E1)
E6. BusinessProcess "Update DC order" (inside E1)
E7. BusinessProcess "Inform DCs" (inside E1)
E8. ApplicationService "DC orders registration service"
E9. ApplicationService "DC order administratoin service"
E10. ApplicationService "DC orders statuses service"
E11. ApplicationComponent "DC order management"
E12. ApplicationService "Production order creation service"
E13. ApplicationService "Shipping order creation service"
E14. ApplicationService "Product availability consultation"
E15. ApplicationService "Distributor information service"
E16. ApplicationComponent "EAI bus"

Relationships:
R1. Triggering from E2 to E3
R2. Triggering from E4 to E5
R3. Triggering from E6 to E7
R4. Triggering from E5 to E6
R5. Serving from E9 to E5
R6. Serving from E9 to E3
R7. Serving from E9 to E4
R8. Serving from E9 to E6
R9. Serving from E10 to E7
R10. Serving from E12 to E11
R11. Serving from E13 to E11
R12. Serving from E14 to E11
R13. Serving from E15 to E11
R14. Serving from E8 to E2
R15. Realization from E11 to E9
R16. Realization from E11 to E8
R17. Realization from E11 to E10
R18. Realization from E16 to E13
R19. Realization from E16 to E12
R20. Realization from E16 to E14
R21. Realization from E16 to E15
