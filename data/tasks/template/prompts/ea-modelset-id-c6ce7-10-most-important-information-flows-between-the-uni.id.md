Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 22 hubungan.
Judul: 10 Most Important Information Flows between the Units

Elemen:
E1. BusinessActor "HQ (Luxembourg)"
E2. BusinessFunction "L2 Finance" (di dalam E1)
E3. BusinessActor "Customer"
E4. BusinessActor "Production Center"
E5. BusinessActor "DC Benelux (Belgium)"
E6. BusinessFunction "DC Customer Relations" (di dalam E5)
E7. BusinessFunction "L2 Sales" (di dalam E4)
E8. BusinessFunction "Commercial" (di dalam E5)
E9. BusinessFunction "Logistics" (di dalam E4)
E10. BusinessFunction "L2 Production" (di dalam E4)
E11. BusinessFunction "DC Finance" (di dalam E5)
E12. BusinessFunction "Distribution" (di dalam E5)
E13. BusinessFunction "Procurement" (di dalam E4)

Hubungan:
R1. Flow dari E2 ke E6 "Cust Credit Assessment"
R2. Flow dari E7 ke E8 "Aggregate Order Info"
R3. Flow dari E7 ke E9 "Shipping Order"
R4. Flow dari E7 ke E10 "Production Order"
R5. Flow dari E9 ke E7 "GDN"
R6. Flow dari E10 ke E9 "Final Products"
R7. Flow dari E13 ke E10 "Raw Materials"
R8. Flow dari E6 ke E2 "Cust Credit Analysis Requirement"
R9. Flow dari E6 ke E3 "Contract"
R10. Flow dari E6 ke E8 "Order Assessment"
R11. Flow dari E8 ke E6 "Cust Exposure Req"
R12. Flow dari E8 ke E3 "Offer"
R13. Flow dari E8 ke E3 "Order Info"
R14. Flow dari E8 ke E3 "Invoice"
R15. Flow dari E8 ke E7 "Aggregate Order"
R16. Flow dari E8 ke E11 "Invoice"
R17. Flow dari E8 ke E12 "Shipping Order"
R18. Flow dari E12 ke E8 "GDN"
R19. Flow dari E12 ke E3 "Delivery Notification"
R20. Flow dari E3 ke E6 "Inquiry"
R21. Flow dari E3 ke E8 "Order"
R22. Flow dari E3 ke E12 "Delivery Confirmation"
