Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 25 elements and 14 relationships.
Title: Zero Trust UC4 Application to Application Communication

Elements:
E1. Label "UC4 Application to Application Communication Application to application access or inter server communication within the enterprise."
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
E16. Grouping "UC4 Application to Application Communication - Implemented Control Measures"
E17. Grouping "UC4 Application to Application Communication - Control Measure"
E18. Requirement "<<Control Measure>> Server to server communication should be restricted (default deny) to only approvedinter application, server or hosts communication" (inside E17)
E19. BusinessService "<<Implemented Control Measure>> Microsegmentation" (inside E16)
E20. Requirement "<<Control Measure>> Applications should be grouped into different zones (micro perimeters) based on the risk level and data within the application" (inside E17)
E21. BusinessService "<<Implemented Control Measure>> Single Sign-On (SSO)" (inside E16)
E22. BusinessService "<<Implemented Control Measure>> Network policies aligned to app micro segments" (inside E16)
E23. Requirement "<<Control Measure>> Apply application level segmentation policies" (inside E17)
E24. ApplicationService "<<Implemented Control Measure>> In-app and session monitoring" (inside E16)
E25. Requirement "<<Control Measure>> Application segmentation should apply regardless of the physical location of the application" (inside E17)

Relationships:
R1. Influence from E16 to E8
R2. Realization from E16 to E17
R3. Specialization from E17 to E12
R4. Realization from E17 to E13
R5. Association from E10 to E16
R6. Association from E6 to E5
R7. Triggering from E2 to E3
R8. Association from E3 to E8
R9. Triggering from E3 to E4
R10. Association from E4 to E8
R11. Influence from E4 to E5
R12. Association from E8 to E10
R13. Realization from E13 to E6
R14. Realization from E12 to E6
