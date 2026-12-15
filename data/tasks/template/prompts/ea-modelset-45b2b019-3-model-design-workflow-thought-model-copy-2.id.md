Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 22 elemen dan 18 hubungan.
Judul: 3. Model Design Workflow - Thought Model (copy)

Elemen:
E1. BusinessProcess "Create/Extend Conceptual model"
E2. BusinessProcess "Create/Maintain Vendor enterprise Physical Model"
E3. BusinessProcess "Create/Extend Enterprise Physical Model"
E4. BusinessProcess "Create/Extend Enterprise Logical Model"
E5. BusinessProcess "Harvest reference models" (di dalam E1)
E6. BusinessProcess "Conceptual ->Logical transformation" (di dalam E4)
E7. BusinessProcess "Create/extend logical model" (di dalam E4)
E8. BusinessProcess "Create/Extend Conceptual Model" (di dalam E1)
E9. BusinessProcess "Logical->Physical Transformation" (di dalam E3)
E10. BusinessProcess "Refine Physical model" (di dalam E3)
E11. BusinessProcess "Transform to Vendor Physical Model" (di dalam E2)
E12. BusinessProcess "Sync model with Vendor Catalog" (di dalam E2)
E13. BusinessProcess "Identify business domains" (di dalam E1)
E14. BusinessProcess "Harvest existing models & DBMS" (di dalam E1)
E15. BusinessFunction "Enrich/harvest Conceptual Model"
E16. BusinessFunction "Transform Conceptual to Enterprise Logical"
E17. BusinessFunction "Enhance Logical Model"
E18. BusinessFunction "Transform to Enterprise Physical"
E19. BusinessFunction "Physical Modelling"
E20. BusinessFunction "Architecture"
E21. BusinessFunction "Modelling"
E22. BusinessProcess "Data Modelling"

Hubungan:
R1. Composition dari E1 ke E15
R2. Triggering dari E13 ke E5
R3. Triggering dari E13 ke E14
R4. Composition dari E4 ke E16
R5. Composition dari E4 ke E17
R6. Triggering dari E6 ke E7
R7. Composition dari E3 ke E19
R8. Composition dari E3 ke E18
R9. Triggering dari E9 ke E10
R10. Composition dari E2 ke E19
R11. Triggering dari E11 ke E12
R12. Composition dari E22 ke E21
R13. Composition dari E22 ke E20 "part of"
R14. Composition dari E21 ke E17
R15. Composition dari E21 ke E18
R16. Composition dari E21 ke E19
R17. Composition dari E21 ke E16
R18. Composition dari E20 ke E15
