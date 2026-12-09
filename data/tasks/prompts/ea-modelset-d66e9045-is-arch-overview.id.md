Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 6 hubungan.
Judul: is-arch-overview

Elemen:
E1. BusinessInteraction "Cross-Border Public eService Delivery"
E2. BusinessInteraction "Identify User and Manage Request" (di dalam E1)
E3. BusinessInteraction "Find and Retrieve Evidence" (di dalam E1)
E4. BusinessInteraction "Review and Process Evidence" (di dalam E1)
E5. BusinessInteraction "Identify and Authenticate User" (di dalam E2)
E6. BusinessInteraction "Manage User Request to Retrieve Evidence" (di dalam E2)
E7. BusinessInteraction "Manage User Consent to Retrieve Personal Data" (di dalam E2)
E8. ApplicationComponent "TOOP User Identifier"
E9. ApplicationFunction "User Identification" (di dalam E8)
E10. ApplicationFunction "User Request Management" (di dalam E8)
E11. ApplicationFunction "User Consent Management" (di dalam E8)
E12. ApplicationComponent ""TOOP Connector""
E13. ApplicationFunction "Semantic Mapping" (di dalam E12)
E14. ApplicationFunction "Routing Metadata Discovery" (di dalam E12)
E15. ApplicationFunction "Data Provider Discovery" (di dalam E12)
E16. ApplicationFunction "Evidence Exchange" (di dalam E12)

Hubungan:
R1. Flow dari E3 ke E4
R2. Flow dari E5 ke E6
R3. Flow dari E6 ke E7
R4. Flow dari E7 ke E3
R5. Realization dari E12 ke E3
R6. Realization dari E8 ke E2
