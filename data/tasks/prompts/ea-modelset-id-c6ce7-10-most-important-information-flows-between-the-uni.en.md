Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 22 relationships.
Title: 10 Most Important Information Flows between the Units

Elements:
E1. BusinessActor "HQ (Luxembourg)"
E2. BusinessFunction "L2 Finance" (inside E1)
E3. BusinessActor "Customer"
E4. BusinessActor "Production Center"
E5. BusinessActor "DC Benelux (Belgium)"
E6. BusinessFunction "DC Customer Relations" (inside E5)
E7. BusinessFunction "L2 Sales" (inside E4)
E8. BusinessFunction "Commercial" (inside E5)
E9. BusinessFunction "Logistics" (inside E4)
E10. BusinessFunction "L2 Production" (inside E4)
E11. BusinessFunction "DC Finance" (inside E5)
E12. BusinessFunction "Distribution" (inside E5)
E13. BusinessFunction "Procurement" (inside E4)

Relationships:
R1. Flow from E2 to E6 "Cust Credit Assessment"
R2. Flow from E7 to E8 "Aggregate Order Info"
R3. Flow from E7 to E9 "Shipping Order"
R4. Flow from E7 to E10 "Production Order"
R5. Flow from E9 to E7 "GDN"
R6. Flow from E10 to E9 "Final Products"
R7. Flow from E13 to E10 "Raw Materials"
R8. Flow from E6 to E2 "Cust Credit Analysis Requirement"
R9. Flow from E6 to E3 "Contract"
R10. Flow from E6 to E8 "Order Assessment"
R11. Flow from E8 to E6 "Cust Exposure Req"
R12. Flow from E8 to E3 "Offer"
R13. Flow from E8 to E3 "Order Info"
R14. Flow from E8 to E3 "Invoice"
R15. Flow from E8 to E7 "Aggregate Order"
R16. Flow from E8 to E11 "Invoice"
R17. Flow from E8 to E12 "Shipping Order"
R18. Flow from E12 to E8 "GDN"
R19. Flow from E12 to E3 "Delivery Notification"
R20. Flow from E3 to E6 "Inquiry"
R21. Flow from E3 to E8 "Order"
R22. Flow from E3 to E12 "Delivery Confirmation"
