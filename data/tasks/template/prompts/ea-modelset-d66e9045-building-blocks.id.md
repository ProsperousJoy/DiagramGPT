Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 21 elemen dan 12 hubungan.
Judul: building-blocks

Elemen:
E1. ApplicationComponent ""TOOP Connector""
E2. ApplicationFunction "Routing Metadata Discovery" (di dalam E1)
E3. ApplicationFunction "Data Provider Discovery" (di dalam E1)
E4. ApplicationFunction "Evidence Exchange" (di dalam E1)
E5. ApplicationFunction "Semantic Mapping" (di dalam E1)
E6. Grouping "eSignature DSI"
E7. Grouping "ETSI"
E8. Grouping "eDelivery DSI"
E9. Grouping "PePPOL"
E10. ApplicationFunction "Participant Lookup" (di dalam E9)
E11. ApplicationFunction "Document Packaging" (di dalam E7)
E12. ApplicationFunction "Message Exchange" (di dalam E8)
E13. ApplicationFunction "Capability Lookup" (di dalam E8)
E14. ApplicationFunction "Dynamic Service Location" (di dalam E8)
E15. ApplicationFunction "Signature Creation" (di dalam E6)
E16. ApplicationComponent "Participant Directory" (di dalam E9)
E17. ApplicationComponent "eSignature" (di dalam E6)
E18. DataObject "Document Container" (di dalam E7)
E19. ApplicationComponent "Access Point" (di dalam E8)
E20. ApplicationComponent "SMP" (di dalam E8)
E21. ApplicationComponent "BDXL" (di dalam E8)

Hubungan:
R1. Aggregation dari E4 ke E11
R2. Serving dari E12 ke E4
R3. Serving dari E13 ke E2
R4. Serving dari E14 ke E2
R5. Assignment dari E19 ke E12
R6. Assignment dari E20 ke E13
R7. Assignment dari E21 ke E14
R8. Access dengan accessType=Write dari E11 ke E18
R9. Serving dari E10 ke E3
R10. Assignment dari E16 ke E10
R11. Serving dari E15 ke E4
R12. Assignment dari E17 ke E15
