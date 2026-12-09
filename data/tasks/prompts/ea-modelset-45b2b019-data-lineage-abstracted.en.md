Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 13 relationships.
Title: Data lineage Abstracted

Elements:
E1. BusinessObject "Business Data Glossary"
E2. Label "The lineage from source systems to the BDG and semantic layer relates business terms to physical artefacts"
E3. BusinessObject "Conceptual Model"
E4. Label "Business use business terms as defined in the BDG to access the analytical layer"
E5. DataObject "Enterprise Logical Model"
E6. DataObject "Analytical Logical Model"
E7. BusinessRole "Business Role"
E8. DataObject "Application Physical Model"
E9. DataObject "DBMS Specific Enterprise Physical Model"
E10. DataObject "Analytical Physical Model"
E11. DataObject "Datamart Physical Model"
E12. BusinessObject "Semantic Layer"
E13. Label "A lineage from source systems to analytical layer trace data flows"

Relationships:
R1. Association from E9 to E5 "derived lineage"
R2. Association from E9 to E10 "ETL lineage"
R3. Association from E3 to E1 "based on"
R4. Association from E1 to E12 "based on"
R5. Association from E1 to E8 "lineage/reference"
R6. Realization from E5 to E3 "Transformed from"
R7. Association from E5 to E6 "lineage"
R8. Association from E8 to E5 "lineage"
R9. Association from E8 to E9 "lineage"
R10. Association from E12 to E11 "access layer"
R11. Association from E10 to E6 "Transformed into"
R12. Association from E10 to E11 "ETL lineage"
R13. Access with accessType=Write from E7 to E12
