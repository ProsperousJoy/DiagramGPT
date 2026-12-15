Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 8 hubungan.
Judul: Data Subscription - Functional View

Elemen:
E1. BusinessEvent "Data Change Required at DC"
E2. BusinessEvent "Data Change Subscribed"
E3. BusinessInteraction "Subscribe to Data Change"
E4. BusinessInteraction "Request Subscription to Data" (di dalam E3)
E5. BusinessInteraction "Locate Data Provider" (di dalam E3)
E6. BusinessInteraction "Transform to DP Data" (di dalam E3)
E7. BusinessProcess "Register Data Subscription" (di dalam E3)
E8. BusinessFunction "Data Provider Management"
E9. BusinessFunction "Evidence Semantics Management"
E10. BusinessFunction "Evidence Event Management"
E11. BusinessFunction "Data Provider Discovery" (di dalam E8)
E12. BusinessFunction "Evidence Semantics Mapping" (di dalam E9)
E13. BusinessFunction "Subscription Management" (di dalam E10)
E14. BusinessRole "Data Consumer"

Hubungan:
R1. Serving dari E13 ke E7
R2. Flow dari E5 ke E6
R3. Flow dari E6 ke E7
R4. Triggering dari E7 ke E2
R5. Flow dari E4 ke E5
R6. Serving dari E11 ke E5
R7. Triggering dari E1 ke E4
R8. Serving dari E12 ke E6
