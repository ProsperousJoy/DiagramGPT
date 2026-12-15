Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 14 hubungan.
Judul: 2a. Business architecture and Conceptual Modelling process

Elemen:
E1. BusinessRole "Business SME"
E2. CourseOfAction "Business Strategy"
E3. Grouping "Business Architecture"
E4. BusinessProcess "business context"
E5. BusinessProcess "Business Capability Modelling" (di dalam E3)
E6. Capability "Business Capabilities"
E7. BusinessProcess "Create/Maintain Conceptual Data Model"
E8. Requirement "KPI"
E9. BusinessProcess "Business Process Modelling" (di dalam E3)
E10. BusinessObject "Conceptual Model"
E11. BusinessObject "Industry Reference Models"
E12. SystemSoftware "DBMS Catalog"
E13. BusinessObject "business glossary"
E14. BusinessObject "Business Data Glossary"

Hubungan:
R1. Access dengan accessType=ReadWrite dari E7 ke E14 "enriched"
R2. Association dari E7 ke E10
R3. Access dengan accessType=Read dari E7 ke E11
R4. Association dari E7 ke E12
R5. Assignment dari E1 ke E7 "consulted"
R6. Association dari E1 ke E3 "consulted"
R7. Realization dari E3 ke E13
R8. Serving dari E3 ke E7
R9. Serving dari E5 ke E9
R10. Association dari E5 ke E6
R11. Serving dari E4 ke E3
R12. Association dari E13 ke E14
R13. Association dari E2 ke E4
R14. Association dari E8 ke E9
