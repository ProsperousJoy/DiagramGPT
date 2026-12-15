Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 14 relationships.
Title: Data lineage 2

Elements:
E1. BusinessObject "Conceptual Model"
E2. BusinessObject "Business Data Glossary"
E3. DataObject "Enterprise Logical Model"
E4. DataObject "Analytical Logical Model"
E5. DataObject "Application Logical Model"
E6. DataObject "Enterprise Physical Model"
E7. DataObject "Analytical Physical Model"
E8. DataObject "Application Physical Model"
E9. DataObject "DBMS Specific Enterprise Physical Model"
E10. BusinessRole "Business Role"
E11. DataObject "Datamart Physical Model"
E12. BusinessObject "Semantic Layer"

Relationships:
R1. Specialization from E11 to E7 "subset of"
R2. Specialization from E9 to E6 "subset of"
R3. Association from E9 to E3 "derived lineage"
R4. Association from E1 to E2 "based on"
R5. Association from E5 to E3 "lineage"
R6. Association from E2 to E12 "based on"
R7. Association from E3 to E6 "Transformed into"
R8. Realization from E3 to E1 "Transformed from"
R9. Association from E3 to E4 "lineage"
R10. Association from E8 to E3 "lineage"
R11. Association from E12 to E11 "access layer"
R12. Specialization from E4 to E3 "Derived from"
R13. Association from E7 to E4 "Transformed into"
R14. Access with accessType=Write from E10 to E12
