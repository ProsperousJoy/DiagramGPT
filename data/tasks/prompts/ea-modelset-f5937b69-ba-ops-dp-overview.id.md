Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 9 hubungan.
Judul: ba-ops-dp-overview

Elemen:
E1. BusinessProcess "Provide Evidence"
E2. BusinessProcess "Check Legitimacy of Evidence Request" (di dalam E1)
E3. BusinessProcess "Authorize User to Access Evidence" (di dalam E1)
E4. BusinessProcess "Extract Data for User" (di dalam E1)
E5. BusinessProcess "Issue Evidence to Requesting CA" (di dalam E1)
E6. BusinessRole "Data Provider"
E7. BusinessFunction "Evidence Provisioning" (di dalam E6)
E8. BusinessFunction "Legal Control" (di dalam E7)
E9. BusinessFunction "User Authorization" (di dalam E7)
E10. BusinessFunction "Evidence Extraction" (di dalam E7)
E11. BusinessFunction "Evidence Transmission" (di dalam E7)
E12. BusinessInteraction "Evidence Exchange"

Hubungan:
R1. Flow dari E2 ke E3
R2. Flow dari E4 ke E5
R3. Flow dari E3 ke E4
R4. Assignment dari E6 ke E1
R5. Serving dari E10 ke E4
R6. Serving dari E11 ke E5
R7. Composition dari E11 ke E12
R8. Serving dari E9 ke E3
R9. Serving dari E8 ke E2
