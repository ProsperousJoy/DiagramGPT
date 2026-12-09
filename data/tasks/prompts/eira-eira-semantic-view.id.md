Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 42 elemen dan 40 hubungan.
Judul: Semantic view

Elemen:
E1. Container "Organisational view"
E2. Contract "Specific Agreement" (di dalam E1)
E3. BusinessRole "Digital Public Service Delivery Consumer" (di dalam E1)
E4. BusinessRole "Digital Public Service Delivery Provider" (di dalam E1)
E5. BusinessRole "Data Owner" (di dalam E1)
E6. Grouping "Semantic Governance content"
E7. Grouping "Semantic Functional content"
E8. Contract "Semantic Interoperability Agreement" (di dalam E6)
E9. Contract "Semantic Agreement" (di dalam E6)
E10. DataObject "Shared Knowledge Base"
E11. DataObject "Data Mapping Catalogue" (di dalam E7)
E12. DataObject "Ontologies Catalogue" (di dalam E7)
E13. DataObject "Data Set Catalogue" (di dalam E7)
E14. BusinessObject "Master Data Policy" (di dalam E6)
E15. DataObject "Base Registry" (di dalam E7)
E16. BusinessObject "Open Data Policy" (di dalam E6)
E17. DataObject "Reference Data" (di dalam E7)
E18. Container "Legal view"
E19. DataObject "Distributed Ledger" (di dalam E7)
E20. DataObject "Data Mapping" (di dalam E7)
E21. DataObject "Ontology" (di dalam E7)
E22. DataObject "Data Set" (di dalam E7)
E23. BusinessObject "Shared Legal Framework" (di dalam E18)
E24. BusinessObject "Data Portability Policy" (di dalam E6)
E25. DataObject "Virtual DataSet" (di dalam E7)
E26. DataObject "Data Policies" (di dalam E7)
E27. Representation "Representation" (di dalam E7)
E28. Representation "Legal Act Representation" (di dalam E7)
E29. DataObject "Data" (di dalam E27)
E30. BusinessObject "Security Policy" (di dalam E6)
E31. Principle "Architecture Principle"
E32. Representation "Open Data" (di dalam E7)
E33. BusinessObject "Privacy Policy" (di dalam E6)
E34. BusinessObject "Data Policy" (di dalam E6)
E35. DataObject "Metadata" (di dalam E7)
E36. Requirement "Detail-Level Architecture Requirement"
E37. DataObject "Forms Structure" (di dalam E7)
E38. DataObject "Data Syntax" (di dalam E7)
E39. DataObject "Data Model" (di dalam E7)
E40. DataObject "Controlled Vocabulary" (di dalam E7)
E41. DataObject "Hash Code" (di dalam E7)
E42. DataObject "Solution Specification"

Hubungan:
R1. Association dari E5 ke E22 "owns"
R2. Association dari E3 ke E9
R3. Association dari E4 ke E9
R4. Composition dari E2 ke E9
R5. Influence dari E23 ke E7
R6. Influence dari E23 ke E6
R7. Aggregation dari E22 ke E29
R8. Aggregation dari E13 ke E22
R9. Association dari E29 ke E19
R10. Aggregation dari E12 ke E21
R11. Association dari E21 ke E29
R12. Aggregation dari E11 ke E20
R13. Aggregation dari E20 ke E29
R14. Specialization dari E28 ke E27
R15. Specialization dari E15 ke E22
R16. Specialization dari E17 ke E22
R17. Specialization dari E26 ke E22
R18. Composition dari E25 ke E22
R19. Specialization dari E32 ke E27
R20. Specialization dari E35 ke E29
R21. Specialization dari E37 ke E35
R22. Specialization dari E38 ke E35
R23. Specialization dari E39 ke E35
R24. Specialization dari E40 ke E35
R25. Specialization dari E41 ke E35
R26. Influence dari E6 ke E7
R27. Specialization dari E14 ke E34
R28. Specialization dari E16 ke E34
R29. Specialization dari E24 ke E34
R30. Specialization dari E8 ke E9
R31. Specialization dari E30 ke E34
R32. Specialization dari E33 ke E34
R33. Aggregation dari E10 ke E6
R34. Aggregation dari E10 ke E7
R35. Influence dari E31 ke E36
R36. Influence dari E31 ke E7
R37. Influence dari E31 ke E6
R38. Association dari E36 ke E7 "Adds granularity"
R39. Association dari E36 ke E6 "Adds granularity"
R40. Realization dari E42 ke E36
