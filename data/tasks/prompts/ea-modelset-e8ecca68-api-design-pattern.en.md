Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 23 elements and 8 relationships.
Title: API Design Pattern

Elements:
E1. BusinessObject "API Architecture Guardrails"
E2. Constraint "API Design Patterns"
E3. BusinessFunction "Service Architecture Standards"
E4. Constraint "Respond with message schemas that are easy to understand and consume" (inside E2)
E5. Constraint "Use a RESTful Approach" (inside E2)
E6. Constraint "Use common information models" (inside E4)
E7. BusinessFunction "Business Intake Management"
E8. Constraint "Use JSON" (inside E2)
E9. Constraint "Standardized error codes" (inside E4)
E10. Constraint "Use URIs to represent resources" (inside E2)
E11. BusinessFunction "API Design"
E12. Constraint "Abstract internal technical details" (inside E4)
E13. Constraint "Always Use HTTPS" (inside E2)
E14. BusinessFunction "API Development"
E15. Constraint "Constraints and Assumptions"
E16. Constraint "Implement stateless interactions" (inside E4)
E17. Constraint "Don't overload verbs" (inside E2)
E18. BusinessFunction "API Scaling"
E19. Constraint "Prefer 'Pull' over 'Push'" (inside E4)
E20. Constraint "USE W3C HTTP Methods" (inside E2)
E21. BusinessFunction "API Security"
E22. Constraint "Bulk Dataset's via API's" (inside E4)
E23. Constraint "Follow properties according to RFC 7231 and RFC 5789:" (inside E2)

Relationships:
R1. Composition from E15 to E2
R2. Association from E1 to E2
R3. Association from E3 to E2
R4. Association from E7 to E2
R5. Association from E11 to E2
R6. Association from E14 to E2
R7. Association from E21 to E2
R8. Association from E18 to E2
