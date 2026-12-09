Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 18 elements and 10 relationships.
Title: API Lifecycle Management

Elements:
E1. BusinessObject "API Architecture Guardrails"
E2. BusinessFunction "Service Architecture Standards"
E3. Requirement "API Lifecycle Management"
E4. Requirement "Use Standard Endpoints" (inside E3)
E5. Requirement "API Ownership" (inside E3)
E6. BusinessFunction "Business Intake Management"
E7. Value "Digital Standards"
E8. BusinessFunction "API Store Operations"
E9. Requirement "API Versioning" (inside E3)
E10. Requirement "Define an SLO up Front" (inside E3)
E11. BusinessFunction "API Lifecycle Management"
E12. BusinessFunction "API Gateway"
E13. Requirement "URI vs Accept Header Versioning" (inside E3)
E14. BusinessFunction "API Monitoring"
E15. Requirement "API Publishing" (inside E3)
E16. Requirement "Non - Functional Requirement"
E17. Requirement "Respect Existing Consumer Dependencies" (inside E3)
E18. BusinessFunction "API Security"

Relationships:
R1. Association from E7 to E3
R2. Specialization from E3 to E16
R3. Association from E1 to E3
R4. Realization from E6 to E3
R5. Realization from E2 to E3
R6. Composition from E11 to E8
R7. Composition from E11 to E12
R8. Realization from E11 to E3
R9. Realization from E18 to E3
R10. Realization from E14 to E3
