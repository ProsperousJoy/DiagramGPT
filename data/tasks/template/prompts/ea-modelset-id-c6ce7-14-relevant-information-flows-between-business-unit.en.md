Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 23 relationships.
Title: 14 Relevant Information Flows between Business Units

Elements:
E1. BusinessActor "HQ (Luxembourg)"
E2. BusinessFunction "L2 Customer Relationship Management" (inside E1)
E3. BusinessFunction "L2 Finance" (inside E1)
E4. BusinessActor "Customer"
E5. BusinessActor "Production Center"
E6. BusinessActor "DC Benelux (Belgium)"
E7. BusinessFunction "DC Customer Relations" (inside E6)
E8. BusinessFunction "L2 Sales" (inside E5)
E9. BusinessFunction "Commercial" (inside E6)
E10. BusinessFunction "Logistics" (inside E5)
E11. BusinessFunction "L2 Production" (inside E5)
E12. BusinessFunction "DC Finance" (inside E6)
E13. BusinessFunction "Distribution" (inside E6)
E14. BusinessFunction "Procurement" (inside E5)

Relationships:
R1. Flow from E3 to E7 "Cust Credit Assessment"
R2. Flow from E2 to E7 "New Cusotmer Approved"
R3. Flow from E8 to E10 "Shipping Order"
R4. Flow from E8 to E11 "Production Order"
R5. Flow from E10 to E8 "GDN"
R6. Flow from E11 to E10 "Final Products"
R7. Flow from E14 to E11 "Raw Materials"
R8. Flow from E7 to E3 "Cust Credit Analysis Requirement"
R9. Flow from E7 to E4 "Contract"
R10. Flow from E7 to E9 "Order Assessment"
R11. Flow from E7 to E2 "New Customer Assessment Request"
R12. Flow from E9 to E7 "Cust Exposure Req"
R13. Flow from E9 to E4 "Offer"
R14. Flow from E9 to E4 "Order Info"
R15. Flow from E9 to E4 "Invoice"
R16. Flow from E9 to E12 "Invoice"
R17. Flow from E9 to E13 "Shipping Order"
R18. Flow from E9 to E8 "Customer Order"
R19. Flow from E13 to E9 "GDN"
R20. Flow from E13 to E4 "Delivery Notification"
R21. Flow from E4 to E7 "Inquiry"
R22. Flow from E4 to E9 "Order"
R23. Flow from E4 to E13 "Delivery Confirmation"
