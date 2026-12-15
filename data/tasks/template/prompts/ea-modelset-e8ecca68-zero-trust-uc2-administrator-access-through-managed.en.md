Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 26 elements and 14 relationships.
Title: Zero Trust UC2 Administrator access through managed devices

Elements:
E1. Label "UC2 Administrator access through managed devices An administrator requires access to an enterprise resource to perform administrative tasks such as application configuration, patching, infrastructure configuration changes, etc., via a managed device."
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
E16. Grouping "UC2 Administrator access through managed devices - Implemented Control Measures"
E17. Grouping "UC2 Administrator access through managed devices - Control Measures"
E18. Requirement "<<Control Measure>> Privileged access for admin purposes should be leveraged by a centralized PAM solution" (inside E17)
E19. BusinessService "<<Implemented Control Measure>> Multi-factor authentication (MFA)" (inside E16)
E20. Requirement "<<Control Measure>> Users authentication should be enhanced with the use of MFA" (inside E17)
E21. ApplicationService "<<Implemented Control Measure>> In-app and session monitoring" (inside E16)
E22. Requirement "<<Control Measure>> Continuous monitoring of user actions for abnormal behavior" (inside E17)
E23. ApplicationService "<<Implemented Control Measure>> Identity Provider" (inside E16)
E24. Requirement "<<Control Measure>> Least privilege principle in place for permissions within the enterprise resources" (inside E17)
E25. ApplicationService "<<Implemented Control Measure>> Conditional access policies" (inside E16)
E26. ApplicationService "<<Implemented Control Measure>> Least privilege access" (inside E16)

Relationships:
R1. Realization from E16 to E17
R2. Association from E16 to E10
R3. Influence from E16 to E8
R4. Specialization from E17 to E12
R5. Realization from E17 to E13
R6. Association from E6 to E5
R7. Triggering from E2 to E3
R8. Association from E3 to E8
R9. Triggering from E3 to E4
R10. Association from E4 to E8
R11. Influence from E4 to E5
R12. Association from E8 to E10
R13. Realization from E13 to E6
R14. Realization from E12 to E6
