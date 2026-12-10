Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 19 elements and 7 relationships.
Title: API Security

Elements:
E1. BusinessObject "API Architecture Guardrails"
E2. Requirement "API Security"
E3. BusinessFunction "Service Architecture Standards"
E4. Requirement "Secure Data in Transit" (inside E2)
E5. Requirement "Token management" (inside E2)
E6. Requirement "Integrate Security Testing" (inside E2)
E7. Requirement "Security Requirement"
E8. BusinessFunction "Business Intake Management"
E9. Requirement "Security by Design" (inside E2)
E10. Requirement "Restrict dynamic or open queries" (inside E2)
E11. Requirement "Audit Access to Sensitive Data" (inside E2)
E12. BusinessFunction "API Security"
E13. Requirement "Do not put Sensitive Data in URIs" (inside E2)
E14. Requirement "Restrict wildcard queries" (inside E2)
E15. Requirement "Monitor and Log API Activity" (inside E2)
E16. BusinessFunction "API Monitoring"
E17. Requirement "Authenticate and Authorize" (inside E2)
E18. Requirement "Use gateways and proxies instead of IP whitelists" (inside E2)
E19. BusinessFunction "API Lifecycle Management"

Relationships:
R1. Association from E12 to E2
R2. Association from E1 to E2
R3. Association from E16 to E2
R4. Association from E19 to E2
R5. Association from E8 to E2
R6. Association from E3 to E2
R7. Specialization from E7 to E2
