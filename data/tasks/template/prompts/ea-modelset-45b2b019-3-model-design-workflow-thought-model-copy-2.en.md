Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 18 relationships.
Title: 3. Model Design Workflow - Thought Model (copy)

Elements:
E1. BusinessProcess "Create/Extend Conceptual model"
E2. BusinessProcess "Create/Maintain Vendor enterprise Physical Model"
E3. BusinessProcess "Create/Extend Enterprise Physical Model"
E4. BusinessProcess "Create/Extend Enterprise Logical Model"
E5. BusinessProcess "Harvest reference models" (inside E1)
E6. BusinessProcess "Conceptual ->Logical transformation" (inside E4)
E7. BusinessProcess "Create/extend logical model" (inside E4)
E8. BusinessProcess "Create/Extend Conceptual Model" (inside E1)
E9. BusinessProcess "Logical->Physical Transformation" (inside E3)
E10. BusinessProcess "Refine Physical model" (inside E3)
E11. BusinessProcess "Transform to Vendor Physical Model" (inside E2)
E12. BusinessProcess "Sync model with Vendor Catalog" (inside E2)
E13. BusinessProcess "Identify business domains" (inside E1)
E14. BusinessProcess "Harvest existing models & DBMS" (inside E1)
E15. BusinessFunction "Enrich/harvest Conceptual Model"
E16. BusinessFunction "Transform Conceptual to Enterprise Logical"
E17. BusinessFunction "Enhance Logical Model"
E18. BusinessFunction "Transform to Enterprise Physical"
E19. BusinessFunction "Physical Modelling"
E20. BusinessFunction "Architecture"
E21. BusinessFunction "Modelling"
E22. BusinessProcess "Data Modelling"

Relationships:
R1. Composition from E1 to E15
R2. Triggering from E13 to E5
R3. Triggering from E13 to E14
R4. Composition from E4 to E16
R5. Composition from E4 to E17
R6. Triggering from E6 to E7
R7. Composition from E3 to E19
R8. Composition from E3 to E18
R9. Triggering from E9 to E10
R10. Composition from E2 to E19
R11. Triggering from E11 to E12
R12. Composition from E22 to E21
R13. Composition from E22 to E20 "part of"
R14. Composition from E21 to E17
R15. Composition from E21 to E18
R16. Composition from E21 to E19
R17. Composition from E21 to E16
R18. Composition from E20 to E15
