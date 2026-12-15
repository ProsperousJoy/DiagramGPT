Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 25 relationships.
Title: Business functions_new

Elements:
E1. BusinessRole "HQ"
E2. BusinessFunction "Customer relationship management" (inside E1)
E3. BusinessFunction "Finance" (inside E1)
E4. BusinessRole "Distribution center"
E5. BusinessRole "Customer"
E6. BusinessRole "Production center"
E7. BusinessFunction "DC Customer relations" (inside E4)
E8. BusinessFunction "Sales" (inside E6)
E9. BusinessFunction "Commercial" (inside E4)
E10. BusinessFunction "Logistics" (inside E6)
E11. BusinessFunction "Production" (inside E6)
E12. BusinessFunction "Distribution" (inside E4)
E13. BusinessFunction "Procurement" (inside E6)
E14. BusinessRole "Bank"
E15. BusinessFunction "DCFinance" (inside E4)

Relationships:
R1. Flow from E2 to E7 "New customer approved"
R2. Flow from E3 to E7 "Customer credit assessment"
R3. Flow from E7 to E9 "Cust. credit profile"
R4. Flow from E7 to E9 "Order assessment"
R5. Flow from E7 to E5 "Contract"
R6. Flow from E7 to E3 "Customer credit analysis request"
R7. Flow from E7 to E2 "New customer assessment request"
R8. Flow from E9 to E7 "Cust. exposure req"
R9. Flow from E9 to E12 "Shipping order"
R10. Flow from E9 to E15 "Invoice"
R11. Flow from E9 to E5 "Offer"
R12. Flow from E9 to E8 "Customer order"
R13. Flow from E9 to E5 "Invoice"
R14. Flow from E9 to E5 "Order info"
R15. Flow from E12 to E9 "GDN"
R16. Flow from E12 to E5 "Delivery notification"
R17. Flow from E13 to E11 "Raw materials"
R18. Flow from E8 to E11 "Production order"
R19. Flow from E8 to E10 "Shipping order"
R20. Flow from E11 to E10 "Final products"
R21. Flow from E10 to E8 "GDN"
R22. Flow from E5 to E7 "Inquiry"
R23. Flow from E5 to E12 "Delivery confirmation"
R24. Flow from E5 to E9 "Order"
R25. Flow from E14 to E15 "Bank statement"
