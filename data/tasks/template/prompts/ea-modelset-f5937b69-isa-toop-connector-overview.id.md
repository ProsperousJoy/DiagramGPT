Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 21 elemen dan 12 hubungan.
Judul: isa-toop-connector-overview

Elemen:
E1. ApplicationComponent "TOOP Connector"
E2. ApplicationFunction "Semantic Mediation" (di dalam E1)
E3. ApplicationFunction "Data Provider Discovery" (di dalam E1)
E4. ApplicationFunction "Routing Metadata Discovery" (di dalam E1)
E5. ApplicationFunction "Evidence Exchange" (di dalam E1)
E6. ApplicationComponent "PePPOL Directory"
E7. ApplicationComponent "eDelivery"
E8. ApplicationComponent "eSignature DSI"
E9. ApplicationComponent "eDocument"
E10. ApplicationFunction "Participant Lookup" (di dalam E6)
E11. ApplicationFunction "Dynamic Service Location" (di dalam E7)
E12. ApplicationFunction "Capability Lookup" (di dalam E7)
E13. ApplicationFunction "Message Exchange" (di dalam E7)
E14. ApplicationFunction "Signature Creation" (di dalam E8)
E15. ApplicationFunction "Document Packaging" (di dalam E9)
E16. ApplicationComponent "Participant Directory" (di dalam E6)
E17. ApplicationComponent "BDXL" (di dalam E7)
E18. ApplicationComponent "SMP" (di dalam E7)
E19. ApplicationComponent "Access Point" (di dalam E7)
E20. ApplicationComponent "eSignature" (di dalam E8)
E21. DataObject "Document Container" (di dalam E9)

Hubungan:
R1. Aggregation dari E5 ke E15
R2. Assignment dari E16 ke E10
R3. Serving dari E10 ke E3
R4. Serving dari E11 ke E4
R5. Serving dari E12 ke E4
R6. Serving dari E13 ke E5
R7. Assignment dari E18 ke E12
R8. Assignment dari E19 ke E13
R9. Assignment dari E17 ke E11
R10. Access dengan accessType=Write dari E15 ke E21
R11. Serving dari E14 ke E5
R12. Assignment dari E20 ke E14
