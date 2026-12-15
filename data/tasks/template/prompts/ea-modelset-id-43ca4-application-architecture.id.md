Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 22 hubungan.
Judul: Application Architecture

Elemen:
E1. Container "Production center"
E2. Container "Distribution center"
E3. ApplicationComponent "Invoicing (Distributors)" (di dalam E1)
E4. ApplicationComponent "Distributors management" (di dalam E1)
E5. ApplicationComponent "DC order management" (di dalam E1)
E6. ApplicationComponent "Order management application" (di dalam E2)
E7. ApplicationComponent "Customer data management application" (di dalam E2)
E8. ApplicationComponent "EAI bus"
E9. ApplicationComponent "ERP" (di dalam E1)
E10. ApplicationComponent "Shipping application" (di dalam E2)
E11. ApplicationComponent "Financial application" (di dalam E2)
E12. ApplicationComponent "Invoicing application" (di dalam E2)
E13. ApplicationComponent "Inventory" (di dalam E9)
E14. ApplicationComponent "Materials management" (di dalam E9)
E15. ApplicationComponent "Shipping application" (di dalam E1)
E16. ApplicationComponent "Production planning" (di dalam E9)
E17. ApplicationComponent "Financial" (di dalam E9)
E18. Container "HQ"
E19. ApplicationComponent "Financial application HQ" (di dalam E18)
E20. ApplicationComponent "Production scheduliing" (di dalam E1)

Hubungan:
R1. Flow dari E7 ke E8
R2. Flow dari E12 ke E8
R3. Flow dari E11 ke E8
R4. Flow dari E6 ke E8
R5. Flow dari E4 ke E8
R6. Flow dari E15 ke E8
R7. Flow dari E3 ke E8
R8. Flow dari E5 ke E8
R9. Flow dari E9 ke E8
R10. Flow dari E9 ke E20
R11. Flow dari E20 ke E9
R12. Flow dari E19 ke E8
R13. Flow dari E8 ke E15
R14. Flow dari E8 ke E4
R15. Flow dari E8 ke E3
R16. Flow dari E8 ke E12
R17. Flow dari E8 ke E11
R18. Flow dari E8 ke E19
R19. Flow dari E8 ke E7
R20. Flow dari E8 ke E6
R21. Flow dari E8 ke E9
R22. Flow dari E8 ke E5
