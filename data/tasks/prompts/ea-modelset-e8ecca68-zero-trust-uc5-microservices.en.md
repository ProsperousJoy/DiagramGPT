Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 23 elements and 14 relationships.
Title: Zero Trust UC5 Microservices

Elements:
E1. Label "UC5 Inter service communication (microservices) Service is initiating multiple calls to another services to perform activities such as read data, store user information (e.g. communication) • Service initiating call on front end service generating sequential calls on backend services"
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
E16. Grouping "UC5 Microservices - Implemented Control Measures"
E17. Requirement "<<Control Measure>> Whitelisting of traffic to deny all connections by default except specific connection that are enabled" (inside E16)
E18. Requirement "<<Control Measure>> Encryption in transit (e.g. Mutual TLS authentication, encrypting payload with JSON webtokens)" (inside E16)
E19. Grouping "UC5 Microservices - Implemented Control Measures"
E20. ApplicationService "<<Implemented Control Measure>> Application Whitelisting and Ring-fencing" (inside E19)
E21. ApplicationService "<<Implemented Control Measure>> Service Mesh" (inside E19)
E22. TechnologyService "<<Implemented Control Measure>> JSON Web Token (JWT)" (inside E19)
E23. TechnologyService "<<Implemented Control Measure>> Encryption in Transit" (inside E19)

Relationships:
R1. Specialization from E16 to E12
R2. Realization from E16 to E13
R3. Realization from E19 to E16
R4. Influence from E19 to E8
R5. Association from E10 to E19
R6. Association from E6 to E5
R7. Triggering from E2 to E3
R8. Triggering from E3 to E4
R9. Association from E3 to E8
R10. Association from E4 to E8
R11. Influence from E4 to E5
R12. Association from E8 to E10
R13. Realization from E13 to E6
R14. Realization from E12 to E6
