Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 5 hubungan.
Judul: 4. Model Development Life Cycle (Enterprise model development) (Minimum)

Elemen:
E1. Grouping "Delivery Train"
E2. BusinessProcess "Epic Backlog" (di dalam E1)
E3. Grouping "Data Architecture"
E4. BusinessProcess "Data Modelling" (di dalam E3)
E5. BusinessFunction "Enrich/harvest Conceptual Model" (di dalam E3)
E6. BusinessFunction "Transform Conceptual to Enterprise Logical" (di dalam E3)
E7. BusinessFunction "Enhance Logical Model" (di dalam E3)
E8. Grouping "Model LC"
E9. Grouping "Enterprise" (di dalam E8)
E10. Grouping "PreProduction" (di dalam E8)
E11. Grouping "Production" (di dalam E8)
E12. DataObject "Conceptual Model" (di dalam E9)
E13. DataObject "Enterprise Logical Model" (di dalam E9)

Hubungan:
R1. Association dari E4 ke E7
R2. Access dengan accessType=ReadWrite dari E7 ke E13
R3. Access dengan accessType=Read dari E6 ke E12
R4. Access dengan accessType=Write dari E6 ke E13
R5. Access dengan accessType=ReadWrite dari E5 ke E12
