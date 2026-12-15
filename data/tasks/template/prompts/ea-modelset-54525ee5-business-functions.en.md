Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 22 relationships.
Title: Business functions

Elements:
E1. BusinessActor "HQ"
E2. BusinessFunction "Finance" (inside E1)
E3. BusinessActor "Production center"
E4. BusinessActor "DC Benelux"
E5. BusinessActor "Customer"
E6. BusinessFunction "DC Customer relations" (inside E4)
E7. BusinessFunction "Sales" (inside E3)
E8. BusinessFunction "Commercial" (inside E4)
E9. BusinessFunction "Logistics" (inside E3)
E10. BusinessFunction "Production" (inside E3)
E11. BusinessFunction "DCFinance" (inside E4)
E12. BusinessFunction "Procurement" (inside E3)
E13. BusinessFunction "Distribution" (inside E4)

Relationships:
R1. Flow from E7 to E10 "Production order"
R2. Flow from E7 to E8 "Aggregate order info"
R3. Flow from E7 to E9 "Shipping order"
R4. Flow from E9 to E7 "GDN"
R5. Flow from E10 to E9 "Final products"
R6. Flow from E12 to E10 "Raw materials"
R7. Flow from E6 to E2 "Cust.credit analysis requirement"
R8. Flow from E6 to E8 "Order assessment"
R9. Flow from E6 to E5 "Contract"
R10. Flow from E8 to E5 "Offer"
R11. Flow from E8 to E6 "Cust. exposure req"
R12. Flow from E8 to E11 "Invoice"
R13. Flow from E8 to E5 "Order info"
R14. Flow from E8 to E7 "Aggregate order"
R15. Flow from E8 to E13 "Shipping order"
R16. Flow from E8 to E5 "Invoice"
R17. Flow from E13 to E5 "Delivery notification"
R18. Flow from E13 to E8 "GDN"
R19. Flow from E5 to E8 "Order"
R20. Flow from E5 to E6 "Inquiry"
R21. Flow from E5 to E13 "Delivery confirmation"
R22. Flow from E2 to E6 "Cust credit assessment"
