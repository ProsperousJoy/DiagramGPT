Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 27 elements and 14 relationships.
Title: Zero Trust UC6 Application Delivery Pipeline Security

Elements:
E1. Label "UC6 Application Delivery Pipeline Security DevOps teams building cloud applications and interacting APIs via managed devices"
E2. BusinessRole "<<Threat Agent>> Attacker"
E3. BusinessEvent "Threat Event"
E4. BusinessEvent "Loss Event"
E5. Assessment "Risk"
E6. Grouping "Zero Trust Control Objectives"
E7. Goal "<<Control Objective>> Enabling the establishment of a secure and resilient enterprise digital security ecosystem in which government services are delivered safely and securely" (inside E6)
E8. Assessment "Vunerability"
E9. Goal "<<Control Objective>> Providing a secure platform that ensures safety and protection of systems and data" (inside E6)
E10. Grouping "Zero Trust Assets"
E11. Resource "<<Asset at Risk>> Data" (inside E10)
E12. Requirement "<<Security Requirement>> Zero Trust Requirements"
E13. Principle "<<Security Principle>> Zero Trust Principles"
E14. Resource "<<Asset at Risk>> Application" (inside E10)
E15. Resource "<<Asset at Risk>> Reputation" (inside E10)
E16. Grouping "UC6 Application Delivery Pipeline Security"
E17. Requirement "<<Control Measure>> Enforce user/developer authentication using MFA to separate domain users for leastprivileged access to production and development system" (inside E16)
E18. Grouping "UC6 Application Delivery Pipeline Security - Implemented Control Measures"
E19. BusinessService "<<Implemented Control Measure>> Multi-factor authentication (MFA)" (inside E18)
E20. Requirement "<<Control Measure>> Enforce authentication and authorization for short term access against Identity and Access Control" (inside E16)
E21. BusinessService "<<Implemented Control Measure>> Security Information and Event Management (SIEM)" (inside E18)
E22. Requirement "<<Control Measure>> The permission should be short term and enforce MFA with jump boxes for Interactive access where applicable" (inside E16)
E23. ApplicationService "<<Implemented Control Measure>> Context based authentication" (inside E18)
E24. Requirement "<<Control Measure>> Enable audit logs" (inside E16)
E25. ApplicationService "<<Implemented Control Measure>> Secrets Management" (inside E18)
E26. Requirement "<<Control Measure>> Enforce segregation of duties" (inside E16)
E27. ApplicationService "<<Implemented Control Measure>> Automation" (inside E18)

Relationships:
R1. Association from E10 to E18
R2. Association from E6 to E5
R3. Triggering from E2 to E3
R4. Triggering from E3 to E4
R5. Association from E3 to E8
R6. Association from E4 to E8
R7. Influence from E4 to E5
R8. Association from E8 to E10
R9. Realization from E13 to E6
R10. Realization from E12 to E6
R11. Influence from E18 to E8
R12. Realization from E18 to E16
R13. Realization from E16 to E13
R14. Specialization from E16 to E12
