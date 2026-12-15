Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 15 relationships.
Title: 1. Data Model Framework - with interfaces

Elements:
E1. Grouping "Business Layer"
E2. BusinessObject "Conceptual Model" (inside E1)
E3. BusinessObject "Business Data Glossary" (inside E1)
E4. Grouping "Enteprise Layer"
E5. DataObject "Message Model" (inside E4)
E6. DataObject "Enterprise Logical Model" (inside E4)
E7. DataObject "Analytical Logical Model" (inside E4)
E8. DataObject "Enterprise Physical Model" (inside E4)
E9. DataObject "Analytical Physical Model" (inside E4)
E10. Grouping "Application,Layer"
E11. DataObject "Interface Model" (inside E10)
E12. DataObject "Application Logical Model" (inside E10)
E13. Grouping "Implementation Layer"
E14. DataObject "Message Schema Model" (inside E13)
E15. DataObject "Application Physical Model" (inside E13)
E16. DataObject "DBMS Specific Enterprise Physical Model" (inside E13)
E17. DataObject "Datamart Physical Model" (inside E13)
E18. Artifact "Payload Schema" (inside E13)
E19. Artifact "DBMS DDL" (inside E13)
E20. Artifact "DBMS DDL" (inside E13)
E21. Artifact "Datamart DDL" (inside E13)
E22. Artifact "Datamart load script" (inside E13)

Relationships:
R1. Realization from E5 to E2 "Transformed from"
R2. Realization from E6 to E2 "Transformed from"
R3. Association from E6 to E8 "Transformed into"
R4. Composition from E6 to E12
R5. Specialization from E7 to E6 "Derived from"
R6. Association from E9 to E7 "Transformed into"
R7. Association from E2 to E3 "based on"
R8. Realization from E20 to E16 "Generated from"
R9. Realization from E18 to E14 "Generated from"
R10. Specialization from E16 to E8 "subset of"
R11. Specialization from E17 to E9 "subset of"
R12. Realization from E21 to E17 "Generated from"
R13. Realization from E22 to E9 "Generated from"
R14. Realization from E19 to E15 "Generated from"
R15. Realization from E12 to E2 "derive"
