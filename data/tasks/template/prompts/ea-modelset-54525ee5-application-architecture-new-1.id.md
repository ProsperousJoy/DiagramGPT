Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 22 hubungan.
Judul: Application architecture_new_1

Elemen:
E1. Container "Production center"
E2. Container "Distribution center"
E3. ApplicationComponent "Shipping application" (di dalam E1)
E4. ApplicationComponent "Invoicing (Distributors)" (di dalam E1)
E5. ApplicationComponent "DC Shipping application" (di dalam E2)
E6. ApplicationComponent "Financial application" (di dalam E2)
E7. ApplicationComponent "Invoicing application" (di dalam E2)
E8. ApplicationComponent "EAI bus"
E9. ApplicationComponent "ERP application" (di dalam E1)
E10. ApplicationComponent "Distributors management" (di dalam E1)
E11. Container "HQ"
E12. ApplicationComponent "CRM system" (di dalam E11)
E13. ApplicationComponent "Financial application HQ" (di dalam E11)
E14. ApplicationComponent "Production scheduliing" (di dalam E1)
E15. ApplicationComponent "Customer order monitoring application" (di dalam E11)

Hubungan:
R1. Flow dari E9 ke E14
R2. Flow dari E9 ke E8
R3. Flow dari E10 ke E8
R4. Flow dari E3 ke E8
R5. Flow dari E4 ke E8
R6. Flow dari E14 ke E9
R7. Flow dari E13 ke E8
R8. Flow dari E12 ke E8
R9. Flow dari E15 ke E8
R10. Flow dari E5 ke E8
R11. Flow dari E7 ke E8
R12. Flow dari E6 ke E8
R13. Flow dari E8 ke E12
R14. Flow dari E8 ke E9
R15. Flow dari E8 ke E15
R16. Flow dari E8 ke E13
R17. Flow dari E8 ke E5
R18. Flow dari E8 ke E7
R19. Flow dari E8 ke E10
R20. Flow dari E8 ke E3
R21. Flow dari E8 ke E6
R22. Flow dari E8 ke E4
