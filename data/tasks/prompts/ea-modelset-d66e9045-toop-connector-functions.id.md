Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 17 hubungan.
Judul: toop-connector-functions

Elemen:
E1. BusinessInteraction "Find and Retrieve Evidence"
E2. BusinessProcess "Provide Evidence" (di dalam E1)
E3. BusinessProcess "Identify Required Evidence" (di dalam E1)
E4. BusinessProcess "Discover Data Provider" (di dalam E1)
E5. BusinessProcess "Request Evidence" (di dalam E1)
E6. BusinessProcess "Receive Evidence" (di dalam E1)
E7. BusinessProcess "Check Request Legitimacy" (di dalam E2)
E8. BusinessProcess "Extract Evidence" (di dalam E2)
E9. BusinessProcess "Transmit Evidence" (di dalam E2)
E10. ApplicationComponent ""TOOP Connector""
E11. ApplicationFunction "Routing Metadata Discovery" (di dalam E10)
E12. ApplicationFunction "Data Provider Discovery" (di dalam E10)
E13. ApplicationFunction "Evidence Exchange" (di dalam E10)
E14. ApplicationFunction "Semantic Mapping" (di dalam E10)

Hubungan:
R1. Flow dari E4 ke E5
R2. Flow dari E3 ke E4
R3. Flow dari E5 ke E2
R4. Flow dari E2 ke E6
R5. Flow dari E7 ke E8
R6. Flow dari E8 ke E9
R7. Serving dari E13 ke E5
R8. Serving dari E13 ke E6
R9. Serving dari E13 ke E9
R10. Serving dari E13 ke E7
R11. Serving dari E14 ke E5
R12. Serving dari E14 ke E6
R13. Serving dari E14 ke E3
R14. Serving dari E14 ke E8
R15. Serving dari E12 ke E4
R16. Serving dari E11 ke E9
R17. Serving dari E11 ke E5
