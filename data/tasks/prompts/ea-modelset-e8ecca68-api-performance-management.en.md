Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 7 relationships.
Title: API Performance Management

Elements:
E1. BusinessObject "API Architecture Guardrails"
E2. Requirement "API Performance Management"
E3. BusinessFunction "Service Architecture Standards"
E4. Requirement "API Load Testing" (inside E2)
E5. BusinessFunction "Business Intake Management"
E6. Requirement "Non - Functional Requirement"
E7. Requirement "Publish Performance Data" (inside E2)
E8. BusinessFunction "API Testing"
E9. Requirement "Performance Monitoring" (inside E2)
E10. BusinessFunction "API Monitoring"
E11. Requirement "API Throttling" (inside E2)
E12. BusinessFunction "API Lifecycle Management"

Relationships:
R1. Specialization from E2 to E6
R2. Association from E1 to E2
R3. Association from E10 to E2
R4. Association from E8 to E2
R5. Association from E5 to E2
R6. Association from E3 to E2
R7. Association from E12 to E2
