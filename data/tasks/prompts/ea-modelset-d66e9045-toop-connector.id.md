Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 6 hubungan.
Judul: toop-connector

Elemen:
E1. BusinessFunction "Evidence Semantics Management"
E2. BusinessFunction "Evidence Semantics Mapping" (di dalam E1)
E3. BusinessFunction "Cross-Border Evidence Exchange"
E4. BusinessFunction "Data Provider Management"
E5. BusinessFunction "Evidence Submission" (di dalam E3)
E6. BusinessFunction "Evidence Reception" (di dalam E3)
E7. BusinessFunction "Data Provider Discovery" (di dalam E4)
E8. BusinessFunction "DP Capability Registration" (di dalam E4)
E9. ApplicationComponent ""TOOP Connector""
E10. ApplicationFunction "Evidence Exchange" (di dalam E9)
E11. ApplicationFunction "Semantic Mapping" (di dalam E9)
E12. ApplicationFunction "Routing Metadata Discovery" (di dalam E9)
E13. ApplicationFunction "Data Provider Discovery" (di dalam E9)
E14. ApplicationFunction "Data Publication"

Hubungan:
R1. Serving dari E12 ke E7
R2. Serving dari E11 ke E2
R3. Serving dari E10 ke E6
R4. Serving dari E10 ke E5
R5. Serving dari E13 ke E7
R6. Realization dari E14 ke E8
