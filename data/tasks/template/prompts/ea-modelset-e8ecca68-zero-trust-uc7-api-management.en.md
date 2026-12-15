Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 14 relationships.
Title: Zero Trust UC7 API Management

Elements:
E1. Label "UC7 API Management The user/device/third party application API calls made to the Government of Canada applications"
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
E16. Grouping "UC7 API Management - Control Measures"
E17. Requirement "<<Control Measure>>Enable identity context in the API traffic to authenticate all packets to the application (or service) whether the APIs are internal or external to the domain" (inside E16)
E18. Grouping "UC7 API Management - Implemented Control Measures"
E19. Requirement "<<Control Measure>> Authentication using user identity, app identity, device identity" (inside E16)
E20. ApplicationService "<<Implemented Control Measure>> Application Whitelisting and Ring-fencing" (inside E18)
E21. Requirement "<<Control Measure>>Enable throttling and cache" (inside E16)
E22. BusinessService "<<Implemented Control Measure>> API (Application Programming Interface) Gateway" (inside E18)

Relationships:
R1. Association from E10 to E18
R2. Association from E6 to E5
R3. Realization from E16 to E13
R4. Specialization from E16 to E12
R5. Triggering from E2 to E3
R6. Association from E3 to E8
R7. Triggering from E3 to E4
R8. Association from E4 to E8
R9. Influence from E4 to E5
R10. Association from E8 to E10
R11. Realization from E13 to E6
R12. Realization from E12 to E6
R13. Influence from E18 to E8
R14. Realization from E18 to E16
