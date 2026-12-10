Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 19 hubungan.
Judul: Application Communication Diagram (Target)

Elemen:
E1. Grouping "Front Office"
E2. ApplicationComponent "Web Portal" (di dalam E1)
E3. ApplicationComponent "Call Center Application" (di dalam E1)
E4. ApplicationComponent "General CRM System" (di dalam E1)
E5. Grouping "Back Office"
E6. ApplicationComponent "ArchiSurance Back Office Suite" (di dalam E5)
E7. ApplicationComponent "Data Warehousing Solution" (di dalam E5)
E8. ApplicationComponent "AUTO-U" (di dalam E6)
E9. ApplicationComponent "P-ADMIN" (di dalam E6)
E10. ApplicationComponent "VERSA-CLAIM" (di dalam E6)
E11. ApplicationComponent "P-CONFIG" (di dalam E6)
E12. ApplicationComponent "BRIMS" (di dalam E6)
E13. Grouping "Shared Service Center"
E14. ApplicationComponent "Document Management System" (di dalam E13)

Hubungan:
R1. Flow dari E7 ke E6
R2. Flow dari E6 ke E7
R3. Flow dari E6 ke E4 "customer data"
R4. Flow dari E6 ke E14 "document data"
R5. Flow dari E9 ke E8
R6. Flow dari E9 ke E10
R7. Flow dari E8 ke E9
R8. Serving dari E11 ke E8
R9. Serving dari E11 ke E9
R10. Serving dari E11 ke E10
R11. Serving dari E12 ke E8
R12. Serving dari E12 ke E10
R13. Serving dari E12 ke E11
R14. Serving dari E12 ke E9
R15. Flow dari E14 ke E6
R16. Flow dari E4 ke E2 "CRM data"
R17. Flow dari E4 ke E3
R18. Flow dari E3 ke E2 "call report"
R19. Flow dari E3 ke E4 "call report"
