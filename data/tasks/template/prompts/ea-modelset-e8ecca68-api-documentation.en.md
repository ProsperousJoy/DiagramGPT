Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 8 relationships.
Title: API Documentation

Elements:
E1. BusinessObject "API Architecture Guardrails"
E2. Requirement "API Documentation"
E3. BusinessFunction "Service Architecture Standards"
E4. Requirement "Publish OpenAPI Specification" (inside E2)
E5. Value "Digital Standards"
E6. BusinessFunction "Business Intake Management"
E7. Requirement "Publish code samples and test data" (inside E2)
E8. BusinessFunction "API Publishing"
E9. Requirement "Non - Functional Requirement"
E10. Requirement "Maintain concise documentation" (inside E2)
E11. BusinessFunction "API Development"
E12. BusinessFunction "API Exploring"
E13. Requirement "Gather Feedback" (inside E2)

Relationships:
R1. Specialization from E2 to E9
R2. Association from E2 to E5
R3. Association from E1 to E2
R4. Realization from E6 to E2
R5. Realization from E3 to E2
R6. Realization from E8 to E2
R7. Realization from E11 to E2
R8. Realization from E12 to E2
