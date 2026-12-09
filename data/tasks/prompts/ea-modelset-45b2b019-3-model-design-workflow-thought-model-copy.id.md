Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 22 elemen dan 20 hubungan.
Judul: 3. Model Design Workflow - Thought Model (copy)

Elemen:
E1. BusinessProcess "Create/Extend Conceptual model"
E2. BusinessProcess "Create/Extend Enterprise Logical Model"
E3. BusinessProcess "Harvest reference models" (di dalam E1)
E4. BusinessProcess "Identify business domains" (di dalam E1)
E5. BusinessProcess "Create/Extend Conceptual Model" (di dalam E1)
E6. BusinessProcess "Conceptual ->Logical transformation" (di dalam E2)
E7. BusinessProcess "Create/extend logical model" (di dalam E2)
E8. BusinessProcess "Harvest existing models & DBMS" (di dalam E1)
E9. BusinessFunction "Enrich/harvest Conceptual Model"
E10. BusinessProcess "Create/Extend Enterprise Physical Model"
E11. BusinessFunction "Transform Conceptual to Enterprise Logical"
E12. BusinessFunction "Enhance Logical Model"
E13. BusinessProcess "Logical->Physical Transformation" (di dalam E10)
E14. BusinessProcess "Refine Physical model" (di dalam E10)
E15. BusinessFunction "Architecture"
E16. BusinessFunction "Modelling"
E17. BusinessFunction "Transform to Enterprise Physical"
E18. BusinessProcess "Data Modelling"
E19. BusinessFunction "Physical Modelling"
E20. BusinessProcess "Create/Maintain Vendor enterprise Physical Model"
E21. BusinessProcess "Transform to Vendor Physical Model" (di dalam E20)
E22. BusinessProcess "Sync model with Vendor Catalog" (di dalam E20)

Hubungan:
R1. Composition dari E1 ke E9
R2. Triggering dari E1 ke E2
R3. Triggering dari E4 ke E3
R4. Triggering dari E2 ke E10
R5. Composition dari E2 ke E11
R6. Composition dari E2 ke E12
R7. Triggering dari E6 ke E7
R8. Triggering dari E10 ke E20
R9. Composition dari E10 ke E19
R10. Composition dari E10 ke E17
R11. Triggering dari E13 ke E14
R12. Composition dari E20 ke E19
R13. Triggering dari E21 ke E22
R14. Composition dari E18 ke E16
R15. Composition dari E18 ke E15 "part of"
R16. Composition dari E16 ke E12
R17. Composition dari E16 ke E17
R18. Composition dari E16 ke E19
R19. Composition dari E16 ke E11
R20. Composition dari E15 ke E9
