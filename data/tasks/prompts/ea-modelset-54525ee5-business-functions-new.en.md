Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 25 relationships.
Title: Business functions_new

Elements:
E1. BusinessRole "HQ"
E2. BusinessFunction "Customer relationship management" (inside E1)
E3. BusinessFunction "Finance" (inside E1)
E4. BusinessRole "Production center"
E5. BusinessRole "Distribution center"
E6. BusinessRole "Customer"
E7. BusinessFunction "DC Customer relations" (inside E5)
E8. BusinessFunction "Sales" (inside E4)
E9. BusinessFunction "Commercial" (inside E5)
E10. BusinessFunction "Production" (inside E4)
E11. BusinessFunction "Logistics" (inside E4)
E12. BusinessFunction "Distribution" (inside E5)
E13. BusinessFunction "Procurement" (inside E4)
E14. BusinessRole "Bank"
E15. BusinessFunction "DCFinance" (inside E5)

Relationships:
R1. Flow from E13 to E10 "Raw materials"
R2. Flow from E8 to E10 "Production order"
R3. Flow from E8 to E11 "Shipping order"
R4. Flow from E11 to E8 "GDN"
R5. Flow from E10 to E11 "Final products"
R6. Flow from E2 to E7 "New customer approved"
R7. Flow from E3 to E7 "Cust credit assessment"
R8. Flow from E7 to E9 "Order assess."
R9. Flow from E7 to E3 "Cust. credit analysis req"
R10. Flow from E7 to E9 "Cust. credit profile"
R11. Flow from E7 to E6 "Contract"
R12. Flow from E7 to E2 "New customer assessment request"
R13. Flow from E9 to E6 "Order info"
R14. Flow from E9 to E8 "Customer order"
R15. Flow from E9 to E15 "Invoice"
R16. Flow from E9 to E6 "Offer"
R17. Flow from E9 to E12 "Shipping order"
R18. Flow from E9 to E6 "Invoice"
R19. Flow from E9 to E7 "Cust. exposure req"
R20. Flow from E12 to E6 "Delivery notification"
R21. Flow from E12 to E9 "GDN"
R22. Flow from E6 to E9 "Order"
R23. Flow from E6 to E12 "Delivery confirmation"
R24. Flow from E6 to E7 "Inquiry"
R25. Flow from E14 to E15 "Bank statement"
