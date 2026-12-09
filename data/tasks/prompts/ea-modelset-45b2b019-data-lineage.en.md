Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 10 relationships.
Title: Data lineage

Elements:
E1. BusinessObject "Conceptual Model"
E2. BusinessObject "Business Data Glossary"
E3. DataObject "Application Logical Model"
E4. DataObject "Enterprise Logical Model"
E5. BusinessObject "Semantic Layer"
E6. DataObject "Enterprise Physical Model"
E7. DataObject "Datamart Physical Model"
E8. DataObject "Application Physical Model"
E9. DataObject "DBMS Specific Enterprise Physical Model"

Relationships:
R1. Association from E7 to E9 "lineage mapping"
R2. Specialization from E9 to E6 "subset of"
R3. Association from E1 to E2 "based on"
R4. Realization from E3 to E1 "derive"
R5. Association from E2 to E5 "based on"
R6. Realization from E4 to E1 "Transformed from"
R7. Association from E4 to E6 "Transformed into"
R8. Composition from E4 to E3
R9. Association from E8 to E6 "lineage"
R10. Association from E5 to E7 "access layer"
