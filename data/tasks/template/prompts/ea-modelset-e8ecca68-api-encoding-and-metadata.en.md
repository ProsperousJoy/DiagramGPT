Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 6 relationships.
Title: API Encoding and Metadata

Elements:
E1. BusinessObject "API Architecture Guardrails"
E2. Requirement "API Encoding and Metadata"
E3. Value "Digital Standards"
E4. BusinessFunction "Service Architecture Standards"
E5. Requirement "Use Unicode for Encoding" (inside E2)
E6. BusinessFunction "Business Intake Management"
E7. Requirement "Standardize Datetime Format" (inside E2)
E8. Requirement "Non - Functional Requirement"
E9. BusinessFunction "API Testing"
E10. Requirement "Support Official Languages" (inside E2)

Relationships:
R1. Specialization from E2 to E8
R2. Association from E1 to E2
R3. Realization from E6 to E2
R4. Realization from E4 to E2
R5. Association from E3 to E2
R6. Realization from E9 to E2
