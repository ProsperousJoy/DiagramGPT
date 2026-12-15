Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 23 hubungan.
Judul: 14 Relevant Information Flows between Business Units

Elemen:
E1. BusinessActor "HQ (Luxembourg)"
E2. BusinessFunction "L2 Customer Relationship Management" (di dalam E1)
E3. BusinessFunction "L2 Finance" (di dalam E1)
E4. BusinessActor "Customer"
E5. BusinessActor "Production Center"
E6. BusinessActor "DC Benelux (Belgium)"
E7. BusinessFunction "DC Customer Relations" (di dalam E6)
E8. BusinessFunction "L2 Sales" (di dalam E5)
E9. BusinessFunction "Commercial" (di dalam E6)
E10. BusinessFunction "Logistics" (di dalam E5)
E11. BusinessFunction "L2 Production" (di dalam E5)
E12. BusinessFunction "DC Finance" (di dalam E6)
E13. BusinessFunction "Distribution" (di dalam E6)
E14. BusinessFunction "Procurement" (di dalam E5)

Hubungan:
R1. Flow dari E3 ke E7 "Cust Credit Assessment"
R2. Flow dari E2 ke E7 "New Cusotmer Approved"
R3. Flow dari E8 ke E10 "Shipping Order"
R4. Flow dari E8 ke E11 "Production Order"
R5. Flow dari E10 ke E8 "GDN"
R6. Flow dari E11 ke E10 "Final Products"
R7. Flow dari E14 ke E11 "Raw Materials"
R8. Flow dari E7 ke E3 "Cust Credit Analysis Requirement"
R9. Flow dari E7 ke E4 "Contract"
R10. Flow dari E7 ke E9 "Order Assessment"
R11. Flow dari E7 ke E2 "New Customer Assessment Request"
R12. Flow dari E9 ke E7 "Cust Exposure Req"
R13. Flow dari E9 ke E4 "Offer"
R14. Flow dari E9 ke E4 "Order Info"
R15. Flow dari E9 ke E4 "Invoice"
R16. Flow dari E9 ke E12 "Invoice"
R17. Flow dari E9 ke E13 "Shipping Order"
R18. Flow dari E9 ke E8 "Customer Order"
R19. Flow dari E13 ke E9 "GDN"
R20. Flow dari E13 ke E4 "Delivery Notification"
R21. Flow dari E4 ke E7 "Inquiry"
R22. Flow dari E4 ke E9 "Order"
R23. Flow dari E4 ke E13 "Delivery Confirmation"
