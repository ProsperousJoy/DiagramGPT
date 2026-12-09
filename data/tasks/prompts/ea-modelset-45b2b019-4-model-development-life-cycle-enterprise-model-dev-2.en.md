Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 5 relationships.
Title: 4. Model Development Life Cycle (Enterprise model development) (Minimum)

Elements:
E1. Grouping "Delivery Train"
E2. BusinessProcess "Epic Backlog" (inside E1)
E3. Grouping "Data Architecture"
E4. BusinessProcess "Data Modelling" (inside E3)
E5. BusinessFunction "Enrich/harvest Conceptual Model" (inside E3)
E6. BusinessFunction "Transform Conceptual to Enterprise Logical" (inside E3)
E7. BusinessFunction "Enhance Logical Model" (inside E3)
E8. Grouping "Model LC"
E9. Grouping "Enterprise" (inside E8)
E10. Grouping "PreProduction" (inside E8)
E11. Grouping "Production" (inside E8)
E12. DataObject "Conceptual Model" (inside E9)
E13. DataObject "Enterprise Logical Model" (inside E9)

Relationships:
R1. Association from E4 to E7
R2. Access with accessType=ReadWrite from E7 to E13
R3. Access with accessType=Read from E6 to E12
R4. Access with accessType=Write from E6 to E13
R5. Access with accessType=ReadWrite from E5 to E12
