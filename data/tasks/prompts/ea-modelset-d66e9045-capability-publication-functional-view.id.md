Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 6 hubungan.
Judul: Capability Publication - Functional View

Elemen:
E1. BusinessProcess "Publish DP Capability"
E2. BusinessInteraction "Publish Supported Data" (di dalam E1)
E3. BusinessInteraction "Transform Data" (di dalam E1)
E4. BusinessProcess "Register DP Capability" (di dalam E1)
E5. BusinessFunction "Provisioning Capability Management"
E6. BusinessFunction "Evidence Semantics Management"
E7. BusinessFunction "Data Provider Management"
E8. BusinessFunction "Provisioning Capability Publication" (di dalam E5)
E9. BusinessFunction "Evidence Semantics Mapping" (di dalam E6)
E10. BusinessFunction "DP Capability Registration" (di dalam E7)
E11. BusinessRole "Data Provider"

Hubungan:
R1. Flow dari E2 ke E3
R2. Flow dari E3 ke E4
R3. Assignment dari E11 ke E5
R4. Serving dari E10 ke E4
R5. Serving dari E9 ke E3
R6. Serving dari E8 ke E2
