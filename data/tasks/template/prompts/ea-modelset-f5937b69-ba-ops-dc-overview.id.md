Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 21 elemen dan 16 hubungan.
Judul: ba-ops-dc-overview

Elemen:
E1. BusinessProcess "Execute Once Only Principle"
E2. BusinessProcess "Authenticate User" (di dalam E1)
E3. BusinessProcess "Identify Required Evidence" (di dalam E1)
E4. BusinessProcess "Ask User Confirmation for Evidence Retrieval" (di dalam E1)
E5. BusinessProcess "Find DP and Request Evidence from DP" (di dalam E1)
E6. BusinessProcess "Process Evidence" (di dalam E1)
E7. BusinessRole "Data Consumer"
E8. BusinessFunction "User Management" (di dalam E7)
E9. BusinessFunction "Evidence Retrieval" (di dalam E7)
E10. BusinessFunction "Evidence Management" (di dalam E7)
E11. BusinessFunction "Evidence Processing" (di dalam E7)
E12. BusinessFunction "Consent Collection" (di dalam E8)
E13. BusinessFunction "Evidence Provider Discovery" (di dalam E9)
E14. BusinessFunction "Evidence Identification" (di dalam E10)
E15. BusinessFunction "User Identification" (di dalam E8)
E16. BusinessFunction "Evidence Requesting" (di dalam E9)
E17. BusinessFunction "User Approval" (di dalam E8)
E18. BusinessFunction "Evidence Interpretation" (di dalam E10)
E19. BusinessInteraction "Identity Exchange"
E20. BusinessInteraction "Competent Authority Information Exchange"
E21. BusinessInteraction "Evidence Request Exchange"

Hubungan:
R1. Assignment dari E7 ke E1
R2. Serving dari E15 ke E2
R3. Composition dari E15 ke E19
R4. Serving dari E12 ke E4
R5. Serving dari E17 ke E6
R6. Serving dari E16 ke E5
R7. Composition dari E16 ke E21
R8. Serving dari E13 ke E5
R9. Composition dari E13 ke E20
R10. Serving dari E14 ke E3
R11. Serving dari E18 ke E6
R12. Serving dari E11 ke E6
R13. Flow dari E2 ke E3
R14. Flow dari E3 ke E4
R15. Flow dari E4 ke E5
R16. Flow dari E5 ke E6
