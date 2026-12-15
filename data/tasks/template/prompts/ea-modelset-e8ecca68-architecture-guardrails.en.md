Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 6 relationships.
Title: Architecture Guardrails

Elements:
E1. BusinessObject "UX Architecture Guardrails"
E2. BusinessObject "Accessibility Architecture Guardrails" (inside E1)
E3. BusinessObject "Digital Experience Architecture Guardrails" (inside E1)
E4. BusinessObject "IAM Architecture Guardrails"
E5. BusinessObject "External User Architecture Guardrails" (inside E4)
E6. BusinessObject "Internal User Architecture Guardrails" (inside E4)
E7. BusinessObject "Zero Trust Architecture Guardrails" (inside E4)
E8. BusinessObject "Data Exchange Architecture Guardrails"
E9. BusinessObject "Architecture Standards"
E10. BusinessObject "Architecture Guardrails"
E11. BusinessObject "API Architecture Guardrails"
E12. BusinessObject "MFT Architecture Guardrails"
E13. BusinessObject "SOA Architecture Guardrails"
E14. BusinessObject "Data Management Architecture Guardrails"
E15. BusinessObject "Master DM Architecture Guardrails" (inside E14)
E16. BusinessObject "Reference DM Architecture Guardrails" (inside E14)
E17. BusinessObject "Data Analytics Architecture Guardrails"
E18. BusinessObject "Insight Reporting Architecture Guardrails" (inside E17)
E19. BusinessObject "Advanced Analytics Architecture Guardrails" (inside E17)
E20. BusinessObject "Open Data Architecture Guardrails" (inside E17)

Relationships:
R1. Specialization from E10 to E1
R2. Specialization from E10 to E14
R3. Specialization from E10 to E4
R4. Specialization from E10 to E8
R5. Specialization from E10 to E17
R6. Association from E9 to E10
