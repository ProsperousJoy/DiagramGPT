Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 19 elemen dan 13 hubungan.
Judul: Evidence Retrieval

Elemen:
E1. BusinessRole "Deputy Data Subject"
E2. BusinessRole "Data Consumer"
E3. BusinessActor "MS-A Administation"
E4. BusinessFunction "Procedure Authorization Management" (di dalam E2)
E5. BusinessFunction "Procedure and Evidence Management" (di dalam E2)
E6. BusinessFunction "Cross-Border Evidence Processing" (di dalam E2)
E7. BusinessRole "Identity Provider"
E8. BusinessCollaboration "Business Collaboration"
E9. BusinessActor "MS-B IdP Organisation"
E10. BusinessFunction "Identification and Authentication" (di dalam E7)
E11. BusinessFunction "Cross-Border Evidence Exchange" (di dalam E8)
E12. BusinessFunction "Evidence Semantics Management" (di dalam E8)
E13. BusinessFunction "Data Provider Management" (di dalam E8)
E14. BusinessRole "Data Provider"
E15. BusinessFunction "Provisioning Capability Management" (di dalam E14)
E16. BusinessFunction "Provisioning Authorization Management" (di dalam E14)
E17. BusinessFunction "Evidence Management" (di dalam E14)
E18. BusinessFunction "Cross-Border Evidence Provision" (di dalam E14)
E19. BusinessActor "MS-B Administration"

Hubungan:
R1. Flow dari E2 ke E7 "Auth Request"
R2. Flow dari E2 ke E8 "Evidence Request"
R3. Flow dari E1 ke E2
R4. Flow dari E7 ke E2 "Authentication"
R5. Flow dari E14 ke E8 "Evidence"
R6. Flow dari E14 ke E8 "Capability Publication"
R7. Assignment dari E9 ke E7
R8. Assignment dari E3 ke E2
R9. Assignment dari E19 ke E14
R10. Composition dari E8 ke E2
R11. Composition dari E8 ke E14
R12. Flow dari E8 ke E2 "Evidence"
R13. Flow dari E8 ke E14 "Evidence Request"
