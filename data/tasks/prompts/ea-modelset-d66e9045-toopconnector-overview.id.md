Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 27 elemen dan 17 hubungan.
Judul: toopconnector-overview

Elemen:
E1. BusinessInteraction "Cross-Border Public eService Delivery"
E2. BusinessInteraction "Identify and Authenticate User" (di dalam E1)
E3. BusinessInteraction "Manage User Request to Retrieve Evidence" (di dalam E1)
E4. BusinessInteraction "Manage User Consent to Retrieve Personal Data" (di dalam E1)
E5. BusinessInteraction "Find and Retrieve Evidence" (di dalam E1)
E6. BusinessInteraction "Review and Process Evidence" (di dalam E1)
E7. ApplicationComponent ""TOOP Connector""
E8. ApplicationFunction "Semantic Mapping" (di dalam E7)
E9. ApplicationFunction "Evidence Exchange" (di dalam E7)
E10. ApplicationFunction "Routing Metadata Discovery" (di dalam E7)
E11. ApplicationFunction "Data Provider Discovery" (di dalam E7)
E12. Grouping "eSignature DSI"
E13. Grouping "ETSI"
E14. Grouping "eDelivery DSI"
E15. Grouping "PePPOL"
E16. ApplicationFunction "Document Packaging" (di dalam E13)
E17. ApplicationFunction "Message Exchange" (di dalam E14)
E18. ApplicationFunction "Capability Lookup" (di dalam E14)
E19. ApplicationFunction "Dynamic Service Location" (di dalam E14)
E20. ApplicationFunction "Participant Lookup" (di dalam E15)
E21. ApplicationFunction "Signature Creation" (di dalam E12)
E22. ApplicationComponent "eSignature" (di dalam E12)
E23. DataObject "Document Container" (di dalam E13)
E24. ApplicationComponent "Access Point" (di dalam E14)
E25. ApplicationComponent "SMP" (di dalam E14)
E26. ApplicationComponent "BDXL" (di dalam E14)
E27. ApplicationComponent "Participant Directory" (di dalam E15)

Hubungan:
R1. Flow dari E2 ke E3
R2. Flow dari E3 ke E4
R3. Flow dari E4 ke E5
R4. Flow dari E5 ke E6
R5. Realization dari E7 ke E5
R6. Aggregation dari E9 ke E16
R7. Serving dari E17 ke E9
R8. Serving dari E18 ke E10
R9. Serving dari E19 ke E10
R10. Assignment dari E24 ke E17
R11. Assignment dari E25 ke E18
R12. Assignment dari E26 ke E19
R13. Access dengan accessType=Write dari E16 ke E23
R14. Serving dari E20 ke E11
R15. Assignment dari E27 ke E20
R16. Serving dari E21 ke E9
R17. Assignment dari E22 ke E21
