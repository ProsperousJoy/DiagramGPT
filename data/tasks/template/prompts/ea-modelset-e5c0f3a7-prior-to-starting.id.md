Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 13 hubungan.
Judul: Prior to Starting

Elemen:
E1. Principle "Government of Canada Digital Standards"
E2. Grouping "Architecture Review"
E3. BusinessService "Reviewing Digital Initiatives" (di dalam E2)
E4. BusinessInterface "Architecture Review Boards" (di dalam E2)
E5. Principle "Directive on Management of Information Technology"
E6. Driver "Mandatory Procedures for Enterprise Architecture Assessment"
E7. BusinessObject "Assessment framework" (di dalam E2)
E8. BusinessProcess "Review Architecture" (di dalam E2)
E9. BusinessRole "Architects" (di dalam E2)
E10. Goal "Ensure departmental alignment"
E11. BusinessActor "Business Actor" (di dalam E2)
E12. BusinessObject "Concept Case"
E13. BusinessActor "OGD Architecture Review Boards (ARB)" (di dalam E11)
E14. BusinessObject "Business Requirement"
E15. Goal "Ensure the GC acts as a single enterprise"
E16. BusinessActor "Government of Canada Enterprise ARB" (di dalam E11)

Hubungan:
R1. Realization dari E2 ke E10 "Realizes"
R2. Realization dari E2 ke E15 "Realizes"
R3. Realization dari E8 ke E3 "Realizes"
R4. Access dengan accessType=Write dari E8 ke E7 "Accesses"
R5. Composition dari E9 ke E4 "Composed"
R6. Assignment dari E9 ke E8 "Assigned"
R7. Assignment dari E11 ke E9 "Assigned"
R8. Assignment dari E4 ke E3
R9. Association dari E1 ke E2 "Associated"
R10. Influence dari E6 ke E10
R11. Association dari E6 ke E2 "Associated"
R12. Influence dari E6 ke E15
R13. Association dari E5 ke E6 "Associated"
