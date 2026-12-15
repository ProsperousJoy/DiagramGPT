Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 22 hubungan.
Judul: Application architecture_new_1

Elemen:
E1. Location "Production Center"
E2. Location "Distribution Center"
E3. ApplicationComponent "Shipping application" (di dalam E1)
E4. ApplicationComponent "Invoicing (Distributors)"
E5. ApplicationComponent "DC Shipping application"
E6. ApplicationComponent "Financial application"
E7. ApplicationComponent "Invoicing application"
E8. ApplicationComponent "EAI bus"
E9. ApplicationComponent "ERP application"
E10. ApplicationComponent "Distributors management"
E11. Location "HQ"
E12. ApplicationComponent "CRM system"
E13. ApplicationComponent "Financial application HQ"
E14. ApplicationComponent "Production scheduliing"
E15. ApplicationComponent "Customer order monitoring application"

Hubungan:
R1. Flow dari E3 ke E8
R2. Flow dari E9 ke E8
R3. Flow dari E9 ke E14
R4. Flow dari E10 ke E8
R5. Flow dari E4 ke E8
R6. Flow dari E14 ke E9
R7. Flow dari E13 ke E8
R8. Flow dari E12 ke E8
R9. Flow dari E15 ke E8
R10. Flow dari E5 ke E8
R11. Flow dari E7 ke E8
R12. Flow dari E8 ke E12
R13. Flow dari E8 ke E13
R14. Flow dari E8 ke E9
R15. Flow dari E8 ke E4
R16. Flow dari E8 ke E10
R17. Flow dari E8 ke E3
R18. Flow dari E8 ke E15
R19. Flow dari E8 ke E5
R20. Flow dari E8 ke E7
R21. Flow dari E8 ke E6
R22. Flow dari E6 ke E8
