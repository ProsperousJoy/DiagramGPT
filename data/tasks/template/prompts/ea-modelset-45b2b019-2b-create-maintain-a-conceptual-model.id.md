Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 20 hubungan.
Judul: 2b. Create/Maintain a Conceptual Model

Elemen:
E1. BusinessRole "Enterprise Architect"
E2. BusinessRole "Data Architect"
E3. BusinessRole "Business SME"
E4. BusinessObject "Industry Reference Models"
E5. Grouping "Business Architecture"
E6. BusinessProcess "Create/Maintain Conceptual Data Model"
E7. Capability "Business Capabilities" (di dalam E5)
E8. BusinessProcess "Harvest reference models" (di dalam E6)
E9. BusinessProcess "Domain Modelling" (di dalam E6)
E10. BusinessProcess "Create/Extend Conceptual Model" (di dalam E6)
E11. BusinessProcess "Identify Business Entities within a domain" (di dalam E6)
E12. Requirement "KPI" (di dalam E5)
E13. AndJunction "Junction" (di dalam E6)
E14. BusinessProcess "Harvest existing models & DBMS" (di dalam E6)
E15. BusinessProcess "Transaction Scripting" (di dalam E6)
E16. BusinessProcess "Business Processes" (di dalam E5)
E17. SystemSoftware "DBMS Catalog"
E18. BusinessObject "Conceptual Model"
E19. BusinessObject "business glossary"
E20. BusinessObject "Business Data Glossary"

Hubungan:
R1. Access dengan accessType=ReadWrite dari E6 ke E20 "enriched"
R2. Triggering dari E8 ke E10
R3. Access dengan accessType=Read dari E8 ke E4 "extract concepts from"
R4. Triggering dari E14 ke E10
R5. Triggering dari E14 ke E8
R6. Access dengan accessType=ReadWrite dari E10 ke E18 "enriched"
R7. Triggering dari E11 ke E13
R8. Triggering dari E13 ke E8
R9. Triggering dari E13 ke E14
R10. Triggering dari E9 ke E11
R11. Triggering dari E15 ke E11
R12. Assignment dari E3 ke E6 "consulted"
R13. Association dari E3 ke E5 "consulted"
R14. Realization dari E17 ke E14 "retrieve"
R15. Realization dari E5 ke E19
R16. Serving dari E5 ke E6
R17. Access dengan accessType=Write dari E16 ke E20 "owned"
R18. Association dari E19 ke E20
R19. Assignment dari E2 ke E6 "responsible for"
R20. Assignment dari E1 ke E5 "primary assignment"
