Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 26 elemen dan 15 hubungan.
Judul: isa-dp-overview

Elemen:
E1. BusinessRole "Data Provider"
E2. BusinessFunction "Evidence Provisioning"
E3. BusinessFunction "Legal Control" (di dalam E2)
E4. BusinessFunction "User Authorization" (di dalam E2)
E5. BusinessFunction "Evidence Extraction" (di dalam E2)
E6. BusinessFunction "Evidence Transmission" (di dalam E2)
E7. BusinessInteraction "Evidence Request Exchange"
E8. ApplicationComponent "TOOP User Management"
E9. ApplicationComponent "TOOP Connector"
E10. ApplicationFunction "Record Matching" (di dalam E8)
E11. ApplicationFunction "Semantic Mediation" (di dalam E9)
E12. ApplicationFunction "Routing Metadata Discovery" (di dalam E9)
E13. ApplicationFunction "Evidence Exchange" (di dalam E9)
E14. ApplicationComponent "eDelivery"
E15. ApplicationComponent "eSignature DSI"
E16. ApplicationComponent "eDocument"
E17. ApplicationFunction "Capability Lookup" (di dalam E14)
E18. ApplicationFunction "Dynamic Service Location" (di dalam E14)
E19. ApplicationFunction "Message Exchange" (di dalam E14)
E20. ApplicationFunction "Signature Creation" (di dalam E15)
E21. ApplicationFunction "Document Packaging" (di dalam E16)
E22. ApplicationComponent "SMP" (di dalam E14)
E23. ApplicationComponent "BDXL" (di dalam E14)
E24. ApplicationComponent "Access Point" (di dalam E14)
E25. ApplicationComponent "eSignature" (di dalam E15)
E26. DataObject "Document Container" (di dalam E16)

Hubungan:
R1. Assignment dari E1 ke E2
R2. Access dengan accessType=Write dari E21 ke E26
R3. Serving dari E18 ke E12
R4. Serving dari E17 ke E12
R5. Serving dari E19 ke E13
R6. Assignment dari E22 ke E17
R7. Assignment dari E24 ke E19
R8. Assignment dari E23 ke E18
R9. Serving dari E20 ke E13
R10. Assignment dari E25 ke E20
R11. Serving dari E13 ke E7
R12. Aggregation dari E13 ke E21
R13. Serving dari E12 ke E7
R14. Serving dari E11 ke E5
R15. Serving dari E10 ke E4
