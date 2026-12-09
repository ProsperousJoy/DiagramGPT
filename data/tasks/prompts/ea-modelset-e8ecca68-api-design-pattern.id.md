Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 23 elemen dan 8 hubungan.
Judul: API Design Pattern

Elemen:
E1. BusinessObject "API Architecture Guardrails"
E2. Constraint "API Design Patterns"
E3. BusinessFunction "Service Architecture Standards"
E4. Constraint "Respond with message schemas that are easy to understand and consume" (di dalam E2)
E5. Constraint "Use a RESTful Approach" (di dalam E2)
E6. Constraint "Use common information models" (di dalam E4)
E7. BusinessFunction "Business Intake Management"
E8. Constraint "Use JSON" (di dalam E2)
E9. Constraint "Standardized error codes" (di dalam E4)
E10. Constraint "Use URIs to represent resources" (di dalam E2)
E11. BusinessFunction "API Design"
E12. Constraint "Abstract internal technical details" (di dalam E4)
E13. Constraint "Always Use HTTPS" (di dalam E2)
E14. BusinessFunction "API Development"
E15. Constraint "Constraints and Assumptions"
E16. Constraint "Implement stateless interactions" (di dalam E4)
E17. Constraint "Don't overload verbs" (di dalam E2)
E18. BusinessFunction "API Scaling"
E19. Constraint "Prefer 'Pull' over 'Push'" (di dalam E4)
E20. Constraint "USE W3C HTTP Methods" (di dalam E2)
E21. BusinessFunction "API Security"
E22. Constraint "Bulk Dataset's via API's" (di dalam E4)
E23. Constraint "Follow properties according to RFC 7231 and RFC 5789:" (di dalam E2)

Hubungan:
R1. Composition dari E15 ke E2
R2. Association dari E1 ke E2
R3. Association dari E3 ke E2
R4. Association dari E7 ke E2
R5. Association dari E11 ke E2
R6. Association dari E14 ke E2
R7. Association dari E21 ke E2
R8. Association dari E18 ke E2
