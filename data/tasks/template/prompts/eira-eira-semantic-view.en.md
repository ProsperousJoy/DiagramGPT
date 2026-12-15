Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 42 elements and 40 relationships.
Title: Semantic view

Elements:
E1. Container "Organisational view"
E2. Contract "Specific Agreement" (inside E1)
E3. BusinessRole "Digital Public Service Delivery Consumer" (inside E1)
E4. BusinessRole "Digital Public Service Delivery Provider" (inside E1)
E5. BusinessRole "Data Owner" (inside E1)
E6. Grouping "Semantic Governance content"
E7. Grouping "Semantic Functional content"
E8. Contract "Semantic Interoperability Agreement" (inside E6)
E9. Contract "Semantic Agreement" (inside E6)
E10. DataObject "Shared Knowledge Base"
E11. DataObject "Data Mapping Catalogue" (inside E7)
E12. DataObject "Ontologies Catalogue" (inside E7)
E13. DataObject "Data Set Catalogue" (inside E7)
E14. BusinessObject "Master Data Policy" (inside E6)
E15. DataObject "Base Registry" (inside E7)
E16. BusinessObject "Open Data Policy" (inside E6)
E17. DataObject "Reference Data" (inside E7)
E18. Container "Legal view"
E19. DataObject "Distributed Ledger" (inside E7)
E20. DataObject "Data Mapping" (inside E7)
E21. DataObject "Ontology" (inside E7)
E22. DataObject "Data Set" (inside E7)
E23. BusinessObject "Shared Legal Framework" (inside E18)
E24. BusinessObject "Data Portability Policy" (inside E6)
E25. DataObject "Virtual DataSet" (inside E7)
E26. DataObject "Data Policies" (inside E7)
E27. Representation "Representation" (inside E7)
E28. Representation "Legal Act Representation" (inside E7)
E29. DataObject "Data" (inside E27)
E30. BusinessObject "Security Policy" (inside E6)
E31. Principle "Architecture Principle"
E32. Representation "Open Data" (inside E7)
E33. BusinessObject "Privacy Policy" (inside E6)
E34. BusinessObject "Data Policy" (inside E6)
E35. DataObject "Metadata" (inside E7)
E36. Requirement "Detail-Level Architecture Requirement"
E37. DataObject "Forms Structure" (inside E7)
E38. DataObject "Data Syntax" (inside E7)
E39. DataObject "Data Model" (inside E7)
E40. DataObject "Controlled Vocabulary" (inside E7)
E41. DataObject "Hash Code" (inside E7)
E42. DataObject "Solution Specification"

Relationships:
R1. Association from E5 to E22 "owns"
R2. Association from E3 to E9
R3. Association from E4 to E9
R4. Composition from E2 to E9
R5. Influence from E23 to E7
R6. Influence from E23 to E6
R7. Aggregation from E22 to E29
R8. Aggregation from E13 to E22
R9. Association from E29 to E19
R10. Aggregation from E12 to E21
R11. Association from E21 to E29
R12. Aggregation from E11 to E20
R13. Aggregation from E20 to E29
R14. Specialization from E28 to E27
R15. Specialization from E15 to E22
R16. Specialization from E17 to E22
R17. Specialization from E26 to E22
R18. Composition from E25 to E22
R19. Specialization from E32 to E27
R20. Specialization from E35 to E29
R21. Specialization from E37 to E35
R22. Specialization from E38 to E35
R23. Specialization from E39 to E35
R24. Specialization from E40 to E35
R25. Specialization from E41 to E35
R26. Influence from E6 to E7
R27. Specialization from E14 to E34
R28. Specialization from E16 to E34
R29. Specialization from E24 to E34
R30. Specialization from E8 to E9
R31. Specialization from E30 to E34
R32. Specialization from E33 to E34
R33. Aggregation from E10 to E6
R34. Aggregation from E10 to E7
R35. Influence from E31 to E36
R36. Influence from E31 to E7
R37. Influence from E31 to E6
R38. Association from E36 to E7 "Adds granularity"
R39. Association from E36 to E6 "Adds granularity"
R40. Realization from E42 to E36
