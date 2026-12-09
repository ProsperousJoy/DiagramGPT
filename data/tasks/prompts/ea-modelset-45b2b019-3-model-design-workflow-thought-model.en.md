Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 6 relationships.
Title: 3. Model Design Workflow - Thought Model

Elements:
E1. BusinessProcess "Create/Extend Enterprise Logical Model"
E2. BusinessProcess "Create/Extend Enterprise Physical Model"
E3. BusinessProcess "Create/Maintain Vendor enterprise Physical Model"
E4. BusinessProcess "Create/Extend Conceptual model"
E5. BusinessProcess "Harvest reference models" (inside E4)
E6. BusinessProcess "Conceptual ->Logical transformation" (inside E1)
E7. BusinessProcess "Create/extend logical model" (inside E1)
E8. BusinessProcess "Logical->Physical Transformation" (inside E2)
E9. BusinessProcess "Refine Physical model" (inside E2)
E10. BusinessProcess "Transform to Vendor Physical Model" (inside E3)
E11. BusinessProcess "Sync model with Vendor Catalog" (inside E3)
E12. BusinessProcess "Identify business domains" (inside E4)
E13. BusinessProcess "Create/Extend Conceptual Model" (inside E4)
E14. BusinessProcess "Harvest existing models & DBMS" (inside E4)

Relationships:
R1. Triggering from E12 to E5
R2. Triggering from E1 to E2
R3. Triggering from E6 to E7
R4. Triggering from E2 to E3
R5. Triggering from E8 to E9
R6. Triggering from E10 to E11
