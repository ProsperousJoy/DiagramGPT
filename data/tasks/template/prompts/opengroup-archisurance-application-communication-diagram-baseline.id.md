Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 19 hubungan.
Judul: Application Communication Diagram (Baseline)

Elemen:
E1. Grouping "Front Office"
E2. ApplicationComponent "Web Portal" (di dalam E1)
E3. ApplicationComponent "Legal Expense CRM System" (di dalam E1)
E4. ApplicationComponent "Call Center Application" (di dalam E1)
E5. ApplicationComponent "General CRM System" (di dalam E1)
E6. Grouping "Back Office"
E7. ApplicationComponent "Home & Away Financial Application" (di dalam E6)
E8. ApplicationComponent "Home & Away Policy Administration" (di dalam E6)
E9. ApplicationComponent "Auto Insurance Application" (di dalam E6)
E10. ApplicationComponent "Legal Expense Back Office System" (di dalam E6)
E11. Grouping "Shared Service Center"
E12. ApplicationComponent "Document Management System" (di dalam E11)

Hubungan:
R1. Flow dari E7 ke E8
R2. Flow dari E10 ke E3 "customer data"
R3. Flow dari E10 ke E12
R4. Flow dari E9 ke E5 "customer data"
R5. Flow dari E9 ke E12
R6. Flow dari E8 ke E7
R7. Flow dari E8 ke E5
R8. Flow dari E8 ke E12
R9. Flow dari E12 ke E7 "document data"
R10. Flow dari E12 ke E8 "document data"
R11. Flow dari E12 ke E9 "document data"
R12. Flow dari E12 ke E10 "document data"
R13. Flow dari E3 ke E2
R14. Flow dari E3 ke E4
R15. Flow dari E5 ke E2 "CRM data"
R16. Flow dari E5 ke E4
R17. Flow dari E4 ke E3
R18. Flow dari E4 ke E2 "call report"
R19. Flow dari E4 ke E5 "call report"
