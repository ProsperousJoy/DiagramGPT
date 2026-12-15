Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 25 hubungan.
Judul: Business functions_new

Elemen:
E1. BusinessRole "HQ"
E2. BusinessFunction "Customer relationship management" (di dalam E1)
E3. BusinessFunction "Finance" (di dalam E1)
E4. BusinessRole "Distribution center"
E5. BusinessRole "Customer"
E6. BusinessRole "Production center"
E7. BusinessFunction "DC Customer relations" (di dalam E4)
E8. BusinessFunction "Sales" (di dalam E6)
E9. BusinessFunction "Commercial" (di dalam E4)
E10. BusinessFunction "Logistics" (di dalam E6)
E11. BusinessFunction "Production" (di dalam E6)
E12. BusinessFunction "Distribution" (di dalam E4)
E13. BusinessFunction "Procurement" (di dalam E6)
E14. BusinessRole "Bank"
E15. BusinessFunction "DCFinance" (di dalam E4)

Hubungan:
R1. Flow dari E2 ke E7 "New customer approved"
R2. Flow dari E3 ke E7 "Customer credit assessment"
R3. Flow dari E7 ke E9 "Cust. credit profile"
R4. Flow dari E7 ke E9 "Order assessment"
R5. Flow dari E7 ke E5 "Contract"
R6. Flow dari E7 ke E3 "Customer credit analysis request"
R7. Flow dari E7 ke E2 "New customer assessment request"
R8. Flow dari E9 ke E7 "Cust. exposure req"
R9. Flow dari E9 ke E12 "Shipping order"
R10. Flow dari E9 ke E15 "Invoice"
R11. Flow dari E9 ke E5 "Offer"
R12. Flow dari E9 ke E8 "Customer order"
R13. Flow dari E9 ke E5 "Invoice"
R14. Flow dari E9 ke E5 "Order info"
R15. Flow dari E12 ke E9 "GDN"
R16. Flow dari E12 ke E5 "Delivery notification"
R17. Flow dari E13 ke E11 "Raw materials"
R18. Flow dari E8 ke E11 "Production order"
R19. Flow dari E8 ke E10 "Shipping order"
R20. Flow dari E11 ke E10 "Final products"
R21. Flow dari E10 ke E8 "GDN"
R22. Flow dari E5 ke E7 "Inquiry"
R23. Flow dari E5 ke E12 "Delivery confirmation"
R24. Flow dari E5 ke E9 "Order"
R25. Flow dari E14 ke E15 "Bank statement"
