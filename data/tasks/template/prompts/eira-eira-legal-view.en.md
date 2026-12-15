Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 24 elements and 18 relationships.
Title: Legal view

Elements:
E1. Container "Organisational view"
E2. Contract "Specific Agreement" (inside E1)
E3. Grouping "Legal Functional content"
E4. Goal "Public Policy Objective" (inside E3)
E5. Grouping "Legal Governance content"
E6. Grouping "Binding power" (inside E3)
E7. BusinessObject "Binding Instrument" (inside E6)
E8. BusinessObject "Non-binding Instrument" (inside E6)
E9. CourseOfAction "Public Policy" (inside E3)
E10. Contract "Legal Agreement" (inside E5)
E11. BusinessObject "Shared Legal Framework"
E12. Contract "Legal Interoperability Agreement" (inside E5)
E13. Container "Semantic view"
E14. BusinessObject "Legal Act" (inside E3)
E15. ValueStream "Granularity of Legal Requirements" (inside E3)
E16. Representation "Legal Act Representation" (inside E13)
E17. BusinessObject "European Legal Act" (inside E14)
E18. BusinessObject "National Legal Act" (inside E14)
E19. Principle "Architecture Principle"
E20. BusinessProcess "Public Policy Cycle" (inside E5)
E21. Requirement "Detail-Level Architecture Requirement"
E22. BusinessObject "Legislation Catalogue" (inside E3)
E23. BusinessObject "Legislation on Data Information and Knowledge Exchange" (inside E3)
E24. DataObject "Solution Specification"

Relationships:
R1. Influence from E5 to E3
R2. Specialization from E12 to E10
R3. Specialization from E10 to E2
R4. Association from E16 to E14
R5. Specialization from E6 to E14
R6. Aggregation from E22 to E14
R7. Realization from E14 to E9
R8. Realization from E14 to E15
R9. Specialization from E23 to E14
R10. Association from E4 to E9
R11. Aggregation from E11 to E5
R12. Aggregation from E11 to E3
R13. Influence from E19 to E3
R14. Influence from E19 to E5
R15. Influence from E19 to E21
R16. Association with isDirected=true from E21 to E3 "Add granularity"
R17. Association with isDirected=true from E21 to E5 "add granularity"
R18. Realization from E24 to E21
