Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 21 elemen dan 25 hubungan.
Judul: 11 Application Landscape of ArchiMetal

Elemen:
E1. Location "Production Center"
E2. Location "Distribution Center"
E3. ApplicationComponent "Invoicing (Distributors)" (di dalam E1)
E4. ApplicationComponent "Distributors Management" (di dalam E1)
E5. ApplicationComponent "DC Order Management" (di dalam E1)
E6. ApplicationComponent "Order Management Application" (di dalam E2)
E7. ApplicationComponent "Customer Data Management Application" (di dalam E2)
E8. ApplicationComponent "EAI Bus"
E9. ApplicationComponent "ERP" (di dalam E1)
E10. ApplicationComponent "Shipping Application (DC)" (di dalam E2)
E11. ApplicationComponent "Financial Application" (di dalam E2)
E12. ApplicationComponent "Invoicing Application" (di dalam E2)
E13. ApplicationComponent "Materials Management" (di dalam E9)
E14. ApplicationComponent "Inventory" (di dalam E9)
E15. ApplicationComponent "Shipping Application (PC)" (di dalam E1)
E16. ApplicationComponent "Production Plannibg" (di dalam E9)
E17. ApplicationComponent "Financial" (di dalam E9)
E18. Location "HQ"
E19. ApplicationComponent "Financial Application (HQ)" (di dalam E18)
E20. ApplicationComponent "Production Scherduling" (di dalam E1)
E21. Label "test view"

Hubungan:
R1. Flow dari E6 ke E8
R2. Flow dari E7 ke E8
R3. Flow dari E10 ke E8
R4. Flow dari E11 ke E8
R5. Flow dari E12 ke E8
R6. Flow dari E19 ke E8
R7. Flow dari E3 ke E8
R8. Flow dari E4 ke E8
R9. Flow dari E5 ke E8
R10. Flow dari E15 ke E8
R11. Flow dari E9 ke E8
R12. Flow dari E9 ke E20
R13. Flow dari E20 ke E9
R14. Flow dari E8 ke E3
R15. Flow dari E8 ke E4
R16. Flow dari E8 ke E5
R17. Flow dari E8 ke E6
R18. Flow dari E8 ke E7
R19. Flow dari E8 ke E15
R20. Flow dari E8 ke E9
R21. Flow dari E8 ke E12
R22. Flow dari E8 ke E11
R23. Flow dari E8 ke E10
R24. Flow dari E8 ke E19
R25. Line dari E21 ke E1
