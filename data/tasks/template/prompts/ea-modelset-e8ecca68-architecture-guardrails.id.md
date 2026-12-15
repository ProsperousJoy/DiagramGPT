Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 6 hubungan.
Judul: Architecture Guardrails

Elemen:
E1. BusinessObject "UX Architecture Guardrails"
E2. BusinessObject "Accessibility Architecture Guardrails" (di dalam E1)
E3. BusinessObject "Digital Experience Architecture Guardrails" (di dalam E1)
E4. BusinessObject "IAM Architecture Guardrails"
E5. BusinessObject "External User Architecture Guardrails" (di dalam E4)
E6. BusinessObject "Internal User Architecture Guardrails" (di dalam E4)
E7. BusinessObject "Zero Trust Architecture Guardrails" (di dalam E4)
E8. BusinessObject "Data Exchange Architecture Guardrails"
E9. BusinessObject "Architecture Standards"
E10. BusinessObject "Architecture Guardrails"
E11. BusinessObject "API Architecture Guardrails"
E12. BusinessObject "MFT Architecture Guardrails"
E13. BusinessObject "SOA Architecture Guardrails"
E14. BusinessObject "Data Management Architecture Guardrails"
E15. BusinessObject "Master DM Architecture Guardrails" (di dalam E14)
E16. BusinessObject "Reference DM Architecture Guardrails" (di dalam E14)
E17. BusinessObject "Data Analytics Architecture Guardrails"
E18. BusinessObject "Insight Reporting Architecture Guardrails" (di dalam E17)
E19. BusinessObject "Advanced Analytics Architecture Guardrails" (di dalam E17)
E20. BusinessObject "Open Data Architecture Guardrails" (di dalam E17)

Hubungan:
R1. Specialization dari E10 ke E1
R2. Specialization dari E10 ke E14
R3. Specialization dari E10 ke E4
R4. Specialization dari E10 ke E8
R5. Specialization dari E10 ke E17
R6. Association dari E9 ke E10
