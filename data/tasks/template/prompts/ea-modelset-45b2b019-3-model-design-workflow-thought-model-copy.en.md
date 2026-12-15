Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 20 relationships.
Title: 3. Model Design Workflow - Thought Model (copy)

Elements:
E1. BusinessProcess "Create/Extend Conceptual model"
E2. BusinessProcess "Create/Extend Enterprise Logical Model"
E3. BusinessProcess "Harvest reference models" (inside E1)
E4. BusinessProcess "Identify business domains" (inside E1)
E5. BusinessProcess "Create/Extend Conceptual Model" (inside E1)
E6. BusinessProcess "Conceptual ->Logical transformation" (inside E2)
E7. BusinessProcess "Create/extend logical model" (inside E2)
E8. BusinessProcess "Harvest existing models & DBMS" (inside E1)
E9. BusinessFunction "Enrich/harvest Conceptual Model"
E10. BusinessProcess "Create/Extend Enterprise Physical Model"
E11. BusinessFunction "Transform Conceptual to Enterprise Logical"
E12. BusinessFunction "Enhance Logical Model"
E13. BusinessProcess "Logical->Physical Transformation" (inside E10)
E14. BusinessProcess "Refine Physical model" (inside E10)
E15. BusinessFunction "Architecture"
E16. BusinessFunction "Modelling"
E17. BusinessFunction "Transform to Enterprise Physical"
E18. BusinessProcess "Data Modelling"
E19. BusinessFunction "Physical Modelling"
E20. BusinessProcess "Create/Maintain Vendor enterprise Physical Model"
E21. BusinessProcess "Transform to Vendor Physical Model" (inside E20)
E22. BusinessProcess "Sync model with Vendor Catalog" (inside E20)

Relationships:
R1. Composition from E1 to E9
R2. Triggering from E1 to E2
R3. Triggering from E4 to E3
R4. Triggering from E2 to E10
R5. Composition from E2 to E11
R6. Composition from E2 to E12
R7. Triggering from E6 to E7
R8. Triggering from E10 to E20
R9. Composition from E10 to E19
R10. Composition from E10 to E17
R11. Triggering from E13 to E14
R12. Composition from E20 to E19
R13. Triggering from E21 to E22
R14. Composition from E18 to E16
R15. Composition from E18 to E15 "part of"
R16. Composition from E16 to E12
R17. Composition from E16 to E17
R18. Composition from E16 to E19
R19. Composition from E16 to E11
R20. Composition from E15 to E9
