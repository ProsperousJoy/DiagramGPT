Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 17 elemen dan 14 hubungan.
Judul: Default View

Elemen:
E1. Container "Business Capabilities"
E2. Container "Business Approach"
E3. Container "Business Entities"
E4. Goal "Digital Survey" (di dalam E1)
E5. BusinessActor "Sales" (di dalam E3)
E6. BusinessService "Data Collection" (di dalam E2)
E7. BusinessFunction "Supply Data" (di dalam E6)
E8. Goal "Gather Member Data" (di dalam E1)
E9. BusinessActor "Business Office" (di dalam E3)
E10. BusinessService "Demographic grouping Service" (di dalam E2)
E11. Goal "Find Demographic Commonalities" (di dalam E1)
E12. BusinessActor "IT" (di dalam E3)
E13. Goal "Predict Churning Members" (di dalam E1)
E14. BusinessService "Churn Prediction Service" (di dalam E2)
E15. Goal "Churning Members Reachout" (di dalam E1)
E16. BusinessService "Reachout to 'at risk' members" (di dalam E2)
E17. BusinessActor "Marketing" (di dalam E3)

Hubungan:
R1. Line dari E2 ke E1
R2. Realization dari E10 ke E11
R3. Realization dari E14 ke E13
R4. Realization dari E16 ke E15
R5. Realization dari E6 ke E8
R6. Realization dari E6 ke E4
R7. Serving dari E7 ke E10
R8. Serving dari E7 ke E14
R9. Assignment dari E17 ke E16
R10. Serving dari E5 ke E6
R11. Assignment dari E12 ke E10
R12. Assignment dari E12 ke E14
R13. Assignment dari E12 ke E6
R14. Serving dari E9 ke E6
