Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 6 hubungan.
Judul: 3. Model Design Workflow - Thought Model

Elemen:
E1. BusinessProcess "Create/Extend Enterprise Logical Model"
E2. BusinessProcess "Create/Extend Enterprise Physical Model"
E3. BusinessProcess "Create/Maintain Vendor enterprise Physical Model"
E4. BusinessProcess "Create/Extend Conceptual model"
E5. BusinessProcess "Harvest reference models" (di dalam E4)
E6. BusinessProcess "Conceptual ->Logical transformation" (di dalam E1)
E7. BusinessProcess "Create/extend logical model" (di dalam E1)
E8. BusinessProcess "Logical->Physical Transformation" (di dalam E2)
E9. BusinessProcess "Refine Physical model" (di dalam E2)
E10. BusinessProcess "Transform to Vendor Physical Model" (di dalam E3)
E11. BusinessProcess "Sync model with Vendor Catalog" (di dalam E3)
E12. BusinessProcess "Identify business domains" (di dalam E4)
E13. BusinessProcess "Create/Extend Conceptual Model" (di dalam E4)
E14. BusinessProcess "Harvest existing models & DBMS" (di dalam E4)

Hubungan:
R1. Triggering dari E12 ke E5
R2. Triggering dari E1 ke E2
R3. Triggering dari E6 ke E7
R4. Triggering dari E2 ke E3
R5. Triggering dari E8 ke E9
R6. Triggering dari E10 ke E11
