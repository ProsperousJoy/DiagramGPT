Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 18 elemen dan 21 hubungan.
Judul: Landscape view

Elemen:
E1. BusinessRole "HQ"
E2. ApplicationComponent "Financial application"
E3. BusinessFunction "Finance"
E4. ApplicationComponent "Customer data management application"
E5. BusinessFunction "Customer relationship management"
E6. BusinessRole "DC Benelux"
E7. ApplicationComponent "Order management application"
E8. BusinessFunction "Commercial"
E9. ApplicationComponent "Shipping application"
E10. ApplicationComponent "Invoicing application"
E11. BusinessFunction "Sales"
E12. ApplicationComponent "DC order management"
E13. BusinessRole "Production center"
E14. ApplicationComponent "Distributors management"
E15. BusinessFunction "Logistics"
E16. ApplicationComponent "ERP"
E17. BusinessFunction "Production"
E18. ApplicationComponent "Distributers invoicing"

Hubungan:
R1. Serving dari E2 ke E1
R2. Serving dari E2 ke E6
R3. Assignment dari E2 ke E3
R4. Serving dari E4 ke E6
R5. Assignment dari E4 ke E5
R6. Assignment dari E7 ke E11
R7. Assignment dari E7 ke E8
R8. Serving dari E7 ke E6
R9. Serving dari E9 ke E6
R10. Serving dari E9 ke E13
R11. Assignment dari E9 ke E15
R12. Serving dari E10 ke E6
R13. Assignment dari E10 ke E8
R14. Assignment dari E12 ke E11
R15. Serving dari E12 ke E13
R16. Serving dari E14 ke E13
R17. Assignment dari E14 ke E11
R18. Serving dari E16 ke E13
R19. Assignment dari E16 ke E17
R20. Assignment dari E18 ke E11
R21. Serving dari E18 ke E13
