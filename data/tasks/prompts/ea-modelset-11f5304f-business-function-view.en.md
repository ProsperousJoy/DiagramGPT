Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 19 relationships.
Title: Business Function View

Elements:
E1. BusinessRole "Intermediary"
E2. BusinessRole "Customer"
E3. BusinessRole "Insurer"
E4. BusinessFunction "Maintaining Intermediary Relations" (inside E3)
E5. BusinessFunction "Maintaining Customer Relations" (inside E3)
E6. BusinessFunction "Contracting" (inside E3)
E7. BusinessFunction "Claims Handling" (inside E3)
E8. BusinessRole "Customer's Bank"
E9. BusinessFunction "Asset Management" (inside E3)
E10. BusinessFunction "Financial Handling" (inside E3)

Relationships:
R1. Flow from E8 to E10
R2. Flow from E9 to E6 "asset info"
R3. Flow from E9 to E10
R4. Flow from E6 to E4 "contract info"
R5. Flow from E6 to E9 "contract info."
R6. Flow from E4 to E6 "customer information"
R7. Flow from E4 to E1 "product info."
R8. Flow from E5 to E7
R9. Flow from E5 to E2 "insurance info"
R10. Flow from E7 to E10
R11. Flow from E7 to E2 "claim info"
R12. Flow from E7 to E5
R13. Flow from E10 to E9 "money"
R14. Flow from E10 to E7
R15. Flow from E10 to E8
R16. Flow from E1 to E4 "cust. info"
R17. Flow from E1 to E2 "Product Information"
R18. Flow from E2 to E1 "Customer Information"
R19. Flow from E2 to E5 "claims"
