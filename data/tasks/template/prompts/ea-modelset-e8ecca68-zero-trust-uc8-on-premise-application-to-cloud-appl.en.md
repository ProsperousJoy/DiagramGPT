Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 27 elements and 14 relationships.
Title: Zero Trust UC8 On Premise Application to Cloud Application

Elements:
E1. Label "UC8 On premise application to cloud application An on premise application requires access to an application hosted within the cloud environment"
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
E16. Grouping "UC8 On Premise Application to Cloud Application - Control Measures"
E17. Grouping "UC8 On Premise Application to Cloud Application - Implemented Control Measures"
E18. Requirement "<<Control Measure>> Applications are verified for proper authentication and authorization before eachsend/connect request" (inside E16)
E19. BusinessService "<<Implemented Control Measure>> Microsegmentation" (inside E17)
E20. Requirement "<<Control Measure>> Ensure only known, allowed traffic or legitimate application communication is allowed by segmentation" (inside E16)
E21. BusinessService "<<Implemented Control Measure>> Single Sign-On (SSO)" (inside E17)
E22. Requirement "<<Control Measure>> Allow permissions only on a least privilege bases i.e. deny by default" (inside E16)
E23. ApplicationService "<<Implemented Control Measure>> Application Whitelisting and Ring-fencing" (inside E17)
E24. Requirement "<<Control Measure>> Continuously log and monitor all traffic between applications and enforce security policies on an ongoing basis" (inside E16)
E25. ApplicationService "<<Implemented Control Measure>> API Security" (inside E17)
E26. Requirement "<<Control Measure>> Ensure data security through end to end encryption at the application level" (inside E16)
E27. ApplicationService "<<Implemented Control Measure>> In-app and session monitoring" (inside E17)

Relationships:
R1. Influence from E17 to E8
R2. Realization from E17 to E16
R3. Specialization from E16 to E12
R4. Realization from E16 to E13
R5. Association from E10 to E17
R6. Association from E6 to E5
R7. Triggering from E2 to E3
R8. Association from E3 to E8
R9. Triggering from E3 to E4
R10. Influence from E4 to E5
R11. Association from E4 to E8
R12. Association from E8 to E10
R13. Realization from E13 to E6
R14. Realization from E12 to E6
