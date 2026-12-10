Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 25 hubungan.
Judul: Business functions_new

Elemen:
E1. BusinessRole "HQ"
E2. BusinessFunction "Customer relationship management" (di dalam E1)
E3. BusinessFunction "Finance" (di dalam E1)
E4. BusinessRole "Production center"
E5. BusinessRole "Distribution center"
E6. BusinessRole "Customer"
E7. BusinessFunction "DC Customer relations" (di dalam E5)
E8. BusinessFunction "Sales" (di dalam E4)
E9. BusinessFunction "Commercial" (di dalam E5)
E10. BusinessFunction "Production" (di dalam E4)
E11. BusinessFunction "Logistics" (di dalam E4)
E12. BusinessFunction "Distribution" (di dalam E5)
E13. BusinessFunction "Procurement" (di dalam E4)
E14. BusinessRole "Bank"
E15. BusinessFunction "DCFinance" (di dalam E5)

Hubungan:
R1. Flow dari E13 ke E10 "Raw materials"
R2. Flow dari E8 ke E10 "Production order"
R3. Flow dari E8 ke E11 "Shipping order"
R4. Flow dari E11 ke E8 "GDN"
R5. Flow dari E10 ke E11 "Final products"
R6. Flow dari E2 ke E7 "New customer approved"
R7. Flow dari E3 ke E7 "Cust credit assessment"
R8. Flow dari E7 ke E9 "Order assess."
R9. Flow dari E7 ke E3 "Cust. credit analysis req"
R10. Flow dari E7 ke E9 "Cust. credit profile"
R11. Flow dari E7 ke E6 "Contract"
R12. Flow dari E7 ke E2 "New customer assessment request"
R13. Flow dari E9 ke E6 "Order info"
R14. Flow dari E9 ke E8 "Customer order"
R15. Flow dari E9 ke E15 "Invoice"
R16. Flow dari E9 ke E6 "Offer"
R17. Flow dari E9 ke E12 "Shipping order"
R18. Flow dari E9 ke E6 "Invoice"
R19. Flow dari E9 ke E7 "Cust. exposure req"
R20. Flow dari E12 ke E6 "Delivery notification"
R21. Flow dari E12 ke E9 "GDN"
R22. Flow dari E6 ke E9 "Order"
R23. Flow dari E6 ke E12 "Delivery confirmation"
R24. Flow dari E6 ke E7 "Inquiry"
R25. Flow dari E14 ke E15 "Bank statement"
