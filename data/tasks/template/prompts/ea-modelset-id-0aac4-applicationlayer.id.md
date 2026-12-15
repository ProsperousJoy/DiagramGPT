Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 12 hubungan.
Judul: ApplicationLayer

Elemen:
E1. ApplicationService "Ordering service"
E2. ApplicationService "Menu Offering Service"
E3. ApplicationService "Filtering Service"
E4. ApplicationInterface "WebApp"
E5. ApplicationInterface "HTTP REST API's"
E6. ApplicationInterface "CRM HTTP REST APIs"
E7. ApplicationInterface "National Health System API"
E8. ApplicationComponent "CRM System"
E9. ApplicationComponent "Order manager"
E10. ApplicationFunction "Order Management" (di dalam E9)
E11. ApplicationFunction "Menu Evaluator" (di dalam E9)
E12. ApplicationFunction "Customer Management" (di dalam E8)
E13. ApplicationFunction "Inventory Management" (di dalam E8)
E14. DataObject "Order"

Hubungan:
R1. Composition dari E9 ke E5
R2. Composition dari E9 ke E4
R3. Realization dari E9 ke E1
R4. Realization dari E9 ke E2
R5. Realization dari E9 ke E3
R6. Access dengan accessType=ReadWrite dari E10 ke E14
R7. Composition dari E8 ke E6
R8. Assignment dari E5 ke E3
R9. Serving dari E7 ke E8
R10. Assignment dari E4 ke E1
R11. Assignment dari E4 ke E2
R12. Serving dari E6 ke E11
