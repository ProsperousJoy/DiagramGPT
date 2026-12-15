Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 5 hubungan.
Judul: CRM structure_new

Elemen:
E1. ApplicationComponent "CRM system"
E2. BusinessObject "Customer data"
E3. ApplicationComponent "Analytics and reporting" (di dalam E1)
E4. ApplicationComponent "Customer data component" (di dalam E1)
E5. BusinessObject "Customer credit profile"
E6. BusinessObject "Contract data"
E7. ApplicationComponent "Order management component" (di dalam E1)
E8. ApplicationComponent "Contracts component" (di dalam E1)
E9. ApplicationComponent "Customer order notifications component" (di dalam E1)
E10. BusinessObject "Order data"

Hubungan:
R1. Access dengan accessType=Write dari E4 ke E2
R2. Access dengan accessType=Write dari E7 ke E10
R3. Access dengan accessType=Write dari E8 ke E6
R4. Access dengan accessType=Read dari E9 ke E10
R5. Composition dari E2 ke E5
