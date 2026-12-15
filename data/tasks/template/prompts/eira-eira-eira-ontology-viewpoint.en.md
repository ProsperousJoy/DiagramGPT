Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 20 relationships.
Title: EIRA Ontology viewpoint

Elements:
E1. Grouping "Solution design of a target digital public service/Documentation of an existing digital public service"
E2. Grouping "Analysis of a target digital public solution"
E3. BusinessObject "Interoperability Dimension" (inside E2)
E4. BusinessObject "EIF Interoperability Level" (inside E2)
E5. Principle "EIF Principle"
E6. Artifact "EIRA Solution Building Block" (inside E1)
E7. Requirement "EIRA Viewpoint" (inside E2)
E8. Requirement "EIRA View" (inside E2)
E9. Principle "Architecture Principle"
E10. Artifact "Solution Building Block" (inside E1)
E11. Artifact "Digital Solution" (inside E1)
E12. Requirement "Key Interoperability Enabler" (inside E2)
E13. Requirement "EIRA Architecture Building Block" (inside E2)
E14. DataObject "Solution Specification" (inside E1)
E15. ApplicationComponent "Interoperable Digital Solution" (inside E1)
E16. Principle "European Library of Architecture Principles"
E17. Requirement "Architecture Building Block" (inside E2)
E18. DataObject "Interoperability Specification" (inside E1)
E19. Requirement "Detail-Level Architecture Requirement" (inside E2)
E20. DataObject "EIRA Library of Interoperability Specifications" (inside E1)
E21. Requirement "Interoperability Aspect" (inside E2)
E22. Requirement "Interoperability Requirement" (inside E2)

Relationships:
R1. Specialization from E22 to E19
R2. Aggregation from E21 to E22
R3. Association from E13 to E3
R4. Specialization from E13 to E17
R5. Specialization from E12 to E13
R6. Aggregation from E7 to E13
R7. Composition from E8 to E13
R8. Association from E8 to E4
R9. Association from E17 to E19 "Adds granularity"
R10. Specialization from E6 to E10
R11. Realization from E6 to E18
R12. Realization from E10 to E14
R13. Composition from E11 to E10
R14. Realization from E11 to E15
R15. Specialization from E18 to E14
R16. Aggregation from E20 to E18
R17. Specialization from E5 to E9
R18. Influence from E9 to E1
R19. Influence from E9 to E2
R20. Aggregation from E16 to E9
