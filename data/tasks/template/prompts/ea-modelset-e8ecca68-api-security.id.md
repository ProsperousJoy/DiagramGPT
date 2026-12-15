Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 19 elemen dan 7 hubungan.
Judul: API Security

Elemen:
E1. BusinessObject "API Architecture Guardrails"
E2. Requirement "API Security"
E3. BusinessFunction "Service Architecture Standards"
E4. Requirement "Secure Data in Transit" (di dalam E2)
E5. Requirement "Token management" (di dalam E2)
E6. Requirement "Integrate Security Testing" (di dalam E2)
E7. Requirement "Security Requirement"
E8. BusinessFunction "Business Intake Management"
E9. Requirement "Security by Design" (di dalam E2)
E10. Requirement "Restrict dynamic or open queries" (di dalam E2)
E11. Requirement "Audit Access to Sensitive Data" (di dalam E2)
E12. BusinessFunction "API Security"
E13. Requirement "Do not put Sensitive Data in URIs" (di dalam E2)
E14. Requirement "Restrict wildcard queries" (di dalam E2)
E15. Requirement "Monitor and Log API Activity" (di dalam E2)
E16. BusinessFunction "API Monitoring"
E17. Requirement "Authenticate and Authorize" (di dalam E2)
E18. Requirement "Use gateways and proxies instead of IP whitelists" (di dalam E2)
E19. BusinessFunction "API Lifecycle Management"

Hubungan:
R1. Association dari E12 ke E2
R2. Association dari E1 ke E2
R3. Association dari E16 ke E2
R4. Association dari E19 ke E2
R5. Association dari E8 ke E2
R6. Association dari E3 ke E2
R7. Specialization dari E7 ke E2
