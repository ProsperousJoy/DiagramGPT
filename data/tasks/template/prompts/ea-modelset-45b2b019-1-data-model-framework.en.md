Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 21 elements and 17 relationships.
Title: 1. Data Model Framework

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
E11. DataObject "Application Logical Model" (inside E10)
E12. Grouping "Implementation Layer"
E13. DataObject "Message Schema Model" (inside E12)
E14. DataObject "Application Physical Model" (inside E12)
E15. DataObject "DBMS Specific Enterprise Physical Model" (inside E12)
E16. DataObject "Datamart Physical Model" (inside E12)
E17. Artifact "Payload Schema" (inside E12)
E18. Artifact "DBMS DDL" (inside E12)
E19. Artifact "DBMS DDL" (inside E12)
E20. Artifact "Datamart DDL" (inside E12)
E21. Artifact "Datamart load script" (inside E12)

Relationships:
R1. Realization from E5 to E2 "Transformed from"
R2. Association from E5 to E13 "derived"
R3. Realization from E6 to E2 "Transformed from"
R4. Association from E6 to E8 "Transformed into"
R5. Composition from E6 to E11
R6. Specialization from E7 to E6 "Derived from"
R7. Association from E9 to E7 "Transformed into"
R8. Association from E2 to E3 "based on"
R9. Realization from E19 to E15 "Generated from"
R10. Realization from E17 to E13 "Generated from"
R11. Specialization from E15 to E8 "subset of"
R12. Specialization from E16 to E9 "subset of"
R13. Realization from E20 to E16 "Generated from"
R14. Realization from E21 to E9 "Generated from"
R15. Realization from E18 to E14 "Generated from"
R16. Realization from E11 to E2 "derive"
R17. Association from E11 to E14 "derived"
