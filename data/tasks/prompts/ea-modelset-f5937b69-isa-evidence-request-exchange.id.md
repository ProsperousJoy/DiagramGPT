Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 12 hubungan.
Judul: isa-evidence-request-exchange

Elemen:
E1. BusinessRole "Data Consumer"
E2. BusinessRole "Data Provider"
E3. BusinessFunction "Evidence Retrieval"
E4. BusinessService "Evidence Request Processing"
E5. BusinessFunction "Evidence Requesting" (di dalam E3)
E6. BusinessInteraction "Evidence Request Exchange"
E7. ApplicationComponent "TOOP Connector"
E8. ApplicationFunction "Routing Metadata Discovery" (di dalam E7)
E9. ApplicationFunction "Evidence Exchange" (di dalam E7)
E10. ApplicationComponent "eDelivery"
E11. ApplicationFunction "Capability Lookup" (di dalam E10)
E12. ApplicationFunction "Dynamic Service Location" (di dalam E10)
E13. ApplicationFunction "Message Exchange" (di dalam E10)
E14. ApplicationComponent "SMP" (di dalam E10)
E15. ApplicationComponent "BDXL" (di dalam E10)
E16. ApplicationComponent "Access Point" (di dalam E10)

Hubungan:
R1. Composition dari E5 ke E6
R2. Serving dari E9 ke E6
R3. Serving dari E8 ke E6
R4. Serving dari E13 ke E9
R5. Assignment dari E16 ke E13
R6. Assignment dari E15 ke E12
R7. Serving dari E11 ke E8
R8. Serving dari E12 ke E8
R9. Assignment dari E14 ke E11
R10. Serving dari E4 ke E6
R11. Assignment dari E1 ke E3
R12. Assignment dari E2 ke E4
