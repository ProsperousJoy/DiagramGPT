Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 27 elemen dan 30 hubungan.
Judul: find-retrieve-evidence-interaction

Elemen:
E1. BusinessInteraction "Find and Retrieve Evidence"
E2. BusinessProcess "Provide Evidence" (di dalam E1)
E3. BusinessProcess "Check Request Legitimacy" (di dalam E2)
E4. BusinessProcess "Extract Evidence" (di dalam E2)
E5. BusinessProcess "Transmit Evidence" (di dalam E2)
E6. BusinessProcess "Identify Required Evidence" (di dalam E1)
E7. BusinessProcess "Discover Data Provider" (di dalam E1)
E8. BusinessProcess "Receive Evidence" (di dalam E1)
E9. BusinessProcess "Request Evidence" (di dalam E1)
E10. BusinessFunction "Cross-Border Evidence Provision"
E11. BusinessFunction "Procedure and Evidence Management"
E12. BusinessFunction "Data Provider Management"
E13. BusinessFunction "Evidence Semantics Management"
E14. BusinessFunction "Cross-Border Evidence Exchange"
E15. BusinessFunction "Evidence Management"
E16. BusinessFunction "Evidence Transmission" (di dalam E10)
E17. BusinessFunction "Procedure and Evidence Mapping" (di dalam E11)
E18. BusinessFunction "Data Provider Discovery" (di dalam E12)
E19. BusinessFunction "Evidence Semantics Mapping" (di dalam E13)
E20. BusinessFunction "Evidence Delivery" (di dalam E14)
E21. BusinessFunction "Evidence Extraction" (di dalam E15)
E22. BusinessFunction "Evidence Management" (di dalam E11)
E23. BusinessFunction "Evidence Request Management" (di dalam E10)
E24. BusinessFunction "DP Capability Registration" (di dalam E12)
E25. BusinessFunction "Evidence Request Delivery" (di dalam E14)
E26. BusinessRole "Data Consumer"
E27. BusinessRole "Data Provider"

Hubungan:
R1. Flow dari E7 ke E9
R2. Flow dari E6 ke E7
R3. Flow dari E9 ke E2
R4. Flow dari E2 ke E8
R5. Flow dari E3 ke E4
R6. Flow dari E4 ke E5
R7. Assignment dari E26 ke E11
R8. Assignment dari E26 ke E14
R9. Assignment dari E26 ke E13
R10. Assignment dari E26 ke E12
R11. Assignment dari E27 ke E15
R12. Assignment dari E27 ke E10
R13. Assignment dari E27 ke E14
R14. Assignment dari E27 ke E13
R15. Assignment dari E27 ke E12
R16. Serving dari E19 ke E7
R17. Serving dari E19 ke E5
R18. Serving dari E19 ke E9
R19. Serving dari E19 ke E8
R20. Serving dari E19 ke E3
R21. Serving dari E18 ke E7
R22. Serving dari E20 ke E5
R23. Serving dari E20 ke E8
R24. Serving dari E25 ke E3
R25. Serving dari E25 ke E9
R26. Serving dari E21 ke E4
R27. Serving dari E16 ke E5
R28. Serving dari E23 ke E3
R29. Serving dari E17 ke E6
R30. Serving dari E22 ke E8
