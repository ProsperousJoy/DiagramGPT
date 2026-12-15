Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 22 hubungan.
Judul: Business functions

Elemen:
E1. BusinessActor "HQ"
E2. BusinessFunction "Finance" (di dalam E1)
E3. BusinessActor "Production center"
E4. BusinessActor "DC Benelux"
E5. BusinessActor "Customer"
E6. BusinessFunction "DC Customer relations" (di dalam E4)
E7. BusinessFunction "Sales" (di dalam E3)
E8. BusinessFunction "Commercial" (di dalam E4)
E9. BusinessFunction "Logistics" (di dalam E3)
E10. BusinessFunction "Production" (di dalam E3)
E11. BusinessFunction "DCFinance" (di dalam E4)
E12. BusinessFunction "Procurement" (di dalam E3)
E13. BusinessFunction "Distribution" (di dalam E4)

Hubungan:
R1. Flow dari E7 ke E10 "Production order"
R2. Flow dari E7 ke E8 "Aggregate order info"
R3. Flow dari E7 ke E9 "Shipping order"
R4. Flow dari E9 ke E7 "GDN"
R5. Flow dari E10 ke E9 "Final products"
R6. Flow dari E12 ke E10 "Raw materials"
R7. Flow dari E6 ke E2 "Cust.credit analysis requirement"
R8. Flow dari E6 ke E8 "Order assessment"
R9. Flow dari E6 ke E5 "Contract"
R10. Flow dari E8 ke E5 "Offer"
R11. Flow dari E8 ke E6 "Cust. exposure req"
R12. Flow dari E8 ke E11 "Invoice"
R13. Flow dari E8 ke E5 "Order info"
R14. Flow dari E8 ke E7 "Aggregate order"
R15. Flow dari E8 ke E13 "Shipping order"
R16. Flow dari E8 ke E5 "Invoice"
R17. Flow dari E13 ke E5 "Delivery notification"
R18. Flow dari E13 ke E8 "GDN"
R19. Flow dari E5 ke E8 "Order"
R20. Flow dari E5 ke E6 "Inquiry"
R21. Flow dari E5 ke E13 "Delivery confirmation"
R22. Flow dari E2 ke E6 "Cust credit assessment"
