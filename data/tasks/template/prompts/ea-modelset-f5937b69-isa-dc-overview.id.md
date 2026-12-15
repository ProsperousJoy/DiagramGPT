Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 43 elemen dan 33 hubungan.
Judul: isa-dc-overview

Elemen:
E1. BusinessRole "Data Consumer"
E2. BusinessFunction "User Management"
E3. BusinessFunction "Evidence Management"
E4. BusinessFunction "Evidence Retrieval"
E5. BusinessFunction "Evidence Processing"
E6. BusinessFunction "User Identification" (di dalam E2)
E7. BusinessFunction "Consent Collection" (di dalam E2)
E8. BusinessFunction "User Approval" (di dalam E2)
E9. BusinessFunction "Evidence Identification" (di dalam E3)
E10. BusinessFunction "Evidence Interpretation" (di dalam E3)
E11. BusinessFunction "Evidence Provider Discovery" (di dalam E4)
E12. BusinessFunction "Evidence Requesting" (di dalam E4)
E13. BusinessInteraction "Identity Exchange"
E14. BusinessInteraction "Competent Authority Information Exchange"
E15. BusinessInteraction "Evidence Request Exchange"
E16. ApplicationComponent "TOOP Connector"
E17. ApplicationComponent "TOOP User Management"
E18. ApplicationFunction "Semantic Mediation" (di dalam E16)
E19. ApplicationFunction "Data Provider Discovery" (di dalam E16)
E20. ApplicationFunction "Routing Metadata Discovery" (di dalam E16)
E21. ApplicationFunction "Evidence Exchange" (di dalam E16)
E22. ApplicationFunction "User Identification" (di dalam E17)
E23. ApplicationFunction "User Request Management" (di dalam E17)
E24. ApplicationComponent "eIDAS eID"
E25. ApplicationComponent "eDelivery"
E26. ApplicationComponent "eDocument"
E27. ApplicationComponent "PePPOL Directory"
E28. ApplicationComponent "eSignature DSI"
E29. ApplicationFunction "Authentication Provision" (di dalam E24)
E30. ApplicationFunction "Attribute Provision" (di dalam E24)
E31. ApplicationFunction "Capability Lookup" (di dalam E25)
E32. ApplicationFunction "Dynamic Service Location" (di dalam E25)
E33. ApplicationFunction "Message Exchange" (di dalam E25)
E34. ApplicationFunction "Document Packaging" (di dalam E26)
E35. ApplicationFunction "Participant Lookup" (di dalam E27)
E36. ApplicationFunction "Signature Creation" (di dalam E28)
E37. ApplicationComponent "SMP" (di dalam E25)
E38. ApplicationComponent "BDXL" (di dalam E25)
E39. ApplicationComponent "Access Point" (di dalam E25)
E40. DataObject "Document Container" (di dalam E26)
E41. ApplicationComponent "eIDAS Node" (di dalam E24)
E42. ApplicationComponent "Participant Directory" (di dalam E27)
E43. ApplicationComponent "eSignature" (di dalam E28)

Hubungan:
R1. Realization dari E16 ke E4
R2. Realization dari E16 ke E3
R3. Serving dari E19 ke E11
R4. Serving dari E20 ke E15
R5. Serving dari E21 ke E15
R6. Aggregation dari E21 ke E34
R7. Serving dari E18 ke E10
R8. Serving dari E18 ke E9
R9. Realization dari E17 ke E2
R10. Serving dari E22 ke E6
R11. Serving dari E23 ke E7
R12. Serving dari E29 ke E22
R13. Serving dari E30 ke E22
R14. Assignment dari E41 ke E29
R15. Assignment dari E41 ke E30
R16. Serving dari E33 ke E21
R17. Serving dari E32 ke E20
R18. Serving dari E31 ke E20
R19. Assignment dari E37 ke E31
R20. Assignment dari E38 ke E32
R21. Assignment dari E39 ke E33
R22. Serving dari E35 ke E19
R23. Assignment dari E42 ke E35
R24. Access dengan accessType=Write dari E34 ke E40
R25. Serving dari E36 ke E21
R26. Assignment dari E43 ke E36
R27. Composition dari E6 ke E13
R28. Composition dari E12 ke E15
R29. Composition dari E11 ke E14
R30. Assignment dari E1 ke E2
R31. Assignment dari E1 ke E4
R32. Assignment dari E1 ke E3
R33. Assignment dari E1 ke E5
