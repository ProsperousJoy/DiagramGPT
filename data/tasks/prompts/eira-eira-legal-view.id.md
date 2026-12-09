Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 24 elemen dan 18 hubungan.
Judul: Legal view

Elemen:
E1. Container "Organisational view"
E2. Contract "Specific Agreement" (di dalam E1)
E3. Grouping "Legal Functional content"
E4. Goal "Public Policy Objective" (di dalam E3)
E5. Grouping "Legal Governance content"
E6. Grouping "Binding power" (di dalam E3)
E7. BusinessObject "Binding Instrument" (di dalam E6)
E8. BusinessObject "Non-binding Instrument" (di dalam E6)
E9. CourseOfAction "Public Policy" (di dalam E3)
E10. Contract "Legal Agreement" (di dalam E5)
E11. BusinessObject "Shared Legal Framework"
E12. Contract "Legal Interoperability Agreement" (di dalam E5)
E13. Container "Semantic view"
E14. BusinessObject "Legal Act" (di dalam E3)
E15. ValueStream "Granularity of Legal Requirements" (di dalam E3)
E16. Representation "Legal Act Representation" (di dalam E13)
E17. BusinessObject "European Legal Act" (di dalam E14)
E18. BusinessObject "National Legal Act" (di dalam E14)
E19. Principle "Architecture Principle"
E20. BusinessProcess "Public Policy Cycle" (di dalam E5)
E21. Requirement "Detail-Level Architecture Requirement"
E22. BusinessObject "Legislation Catalogue" (di dalam E3)
E23. BusinessObject "Legislation on Data Information and Knowledge Exchange" (di dalam E3)
E24. DataObject "Solution Specification"

Hubungan:
R1. Influence dari E5 ke E3
R2. Specialization dari E12 ke E10
R3. Specialization dari E10 ke E2
R4. Association dari E16 ke E14
R5. Specialization dari E6 ke E14
R6. Aggregation dari E22 ke E14
R7. Realization dari E14 ke E9
R8. Realization dari E14 ke E15
R9. Specialization dari E23 ke E14
R10. Association dari E4 ke E9
R11. Aggregation dari E11 ke E5
R12. Aggregation dari E11 ke E3
R13. Influence dari E19 ke E3
R14. Influence dari E19 ke E5
R15. Influence dari E19 ke E21
R16. Association dengan isDirected=true dari E21 ke E3 "Add granularity"
R17. Association dengan isDirected=true dari E21 ke E5 "add granularity"
R18. Realization dari E24 ke E21
