Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 18 elemen dan 10 hubungan.
Judul: API Lifecycle Management

Elemen:
E1. BusinessObject "API Architecture Guardrails"
E2. BusinessFunction "Service Architecture Standards"
E3. Requirement "API Lifecycle Management"
E4. Requirement "Use Standard Endpoints" (di dalam E3)
E5. Requirement "API Ownership" (di dalam E3)
E6. BusinessFunction "Business Intake Management"
E7. Value "Digital Standards"
E8. BusinessFunction "API Store Operations"
E9. Requirement "API Versioning" (di dalam E3)
E10. Requirement "Define an SLO up Front" (di dalam E3)
E11. BusinessFunction "API Lifecycle Management"
E12. BusinessFunction "API Gateway"
E13. Requirement "URI vs Accept Header Versioning" (di dalam E3)
E14. BusinessFunction "API Monitoring"
E15. Requirement "API Publishing" (di dalam E3)
E16. Requirement "Non - Functional Requirement"
E17. Requirement "Respect Existing Consumer Dependencies" (di dalam E3)
E18. BusinessFunction "API Security"

Hubungan:
R1. Association dari E7 ke E3
R2. Specialization dari E3 ke E16
R3. Association dari E1 ke E3
R4. Realization dari E6 ke E3
R5. Realization dari E2 ke E3
R6. Composition dari E11 ke E8
R7. Composition dari E11 ke E12
R8. Realization dari E11 ke E3
R9. Realization dari E18 ke E3
R10. Realization dari E14 ke E3
