Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 27 elemen dan 14 hubungan.
Judul: Zero Trust UC6 Application Delivery Pipeline Security

Elemen:
E1. Label "UC6 Application Delivery Pipeline Security DevOps teams building cloud applications and interacting APIs via managed devices"
E2. BusinessRole "<<Threat Agent>> Attacker"
E3. BusinessEvent "Threat Event"
E4. BusinessEvent "Loss Event"
E5. Assessment "Risk"
E6. Grouping "Zero Trust Control Objectives"
E7. Goal "<<Control Objective>> Enabling the establishment of a secure and resilient enterprise digital security ecosystem in which government services are delivered safely and securely" (di dalam E6)
E8. Assessment "Vunerability"
E9. Goal "<<Control Objective>> Providing a secure platform that ensures safety and protection of systems and data" (di dalam E6)
E10. Grouping "Zero Trust Assets"
E11. Resource "<<Asset at Risk>> Data" (di dalam E10)
E12. Requirement "<<Security Requirement>> Zero Trust Requirements"
E13. Principle "<<Security Principle>> Zero Trust Principles"
E14. Resource "<<Asset at Risk>> Application" (di dalam E10)
E15. Resource "<<Asset at Risk>> Reputation" (di dalam E10)
E16. Grouping "UC6 Application Delivery Pipeline Security"
E17. Requirement "<<Control Measure>> Enforce user/developer authentication using MFA to separate domain users for leastprivileged access to production and development system" (di dalam E16)
E18. Grouping "UC6 Application Delivery Pipeline Security - Implemented Control Measures"
E19. BusinessService "<<Implemented Control Measure>> Multi-factor authentication (MFA)" (di dalam E18)
E20. Requirement "<<Control Measure>> Enforce authentication and authorization for short term access against Identity and Access Control" (di dalam E16)
E21. BusinessService "<<Implemented Control Measure>> Security Information and Event Management (SIEM)" (di dalam E18)
E22. Requirement "<<Control Measure>> The permission should be short term and enforce MFA with jump boxes for Interactive access where applicable" (di dalam E16)
E23. ApplicationService "<<Implemented Control Measure>> Context based authentication" (di dalam E18)
E24. Requirement "<<Control Measure>> Enable audit logs" (di dalam E16)
E25. ApplicationService "<<Implemented Control Measure>> Secrets Management" (di dalam E18)
E26. Requirement "<<Control Measure>> Enforce segregation of duties" (di dalam E16)
E27. ApplicationService "<<Implemented Control Measure>> Automation" (di dalam E18)

Hubungan:
R1. Association dari E10 ke E18
R2. Association dari E6 ke E5
R3. Triggering dari E2 ke E3
R4. Triggering dari E3 ke E4
R5. Association dari E3 ke E8
R6. Association dari E4 ke E8
R7. Influence dari E4 ke E5
R8. Association dari E8 ke E10
R9. Realization dari E13 ke E6
R10. Realization dari E12 ke E6
R11. Influence dari E18 ke E8
R12. Realization dari E18 ke E16
R13. Realization dari E16 ke E13
R14. Specialization dari E16 ke E12
