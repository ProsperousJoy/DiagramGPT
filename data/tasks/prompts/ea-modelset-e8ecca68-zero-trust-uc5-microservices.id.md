Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 23 elemen dan 14 hubungan.
Judul: Zero Trust UC5 Microservices

Elemen:
E1. Label "UC5 Inter service communication (microservices) Service is initiating multiple calls to another services to perform activities such as read data, store user information (e.g. communication) • Service initiating call on front end service generating sequential calls on backend services"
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
E16. Grouping "UC5 Microservices - Implemented Control Measures"
E17. Requirement "<<Control Measure>> Whitelisting of traffic to deny all connections by default except specific connection that are enabled" (di dalam E16)
E18. Requirement "<<Control Measure>> Encryption in transit (e.g. Mutual TLS authentication, encrypting payload with JSON webtokens)" (di dalam E16)
E19. Grouping "UC5 Microservices - Implemented Control Measures"
E20. ApplicationService "<<Implemented Control Measure>> Application Whitelisting and Ring-fencing" (di dalam E19)
E21. ApplicationService "<<Implemented Control Measure>> Service Mesh" (di dalam E19)
E22. TechnologyService "<<Implemented Control Measure>> JSON Web Token (JWT)" (di dalam E19)
E23. TechnologyService "<<Implemented Control Measure>> Encryption in Transit" (di dalam E19)

Hubungan:
R1. Specialization dari E16 ke E12
R2. Realization dari E16 ke E13
R3. Realization dari E19 ke E16
R4. Influence dari E19 ke E8
R5. Association dari E10 ke E19
R6. Association dari E6 ke E5
R7. Triggering dari E2 ke E3
R8. Triggering dari E3 ke E4
R9. Association dari E3 ke E8
R10. Association dari E4 ke E8
R11. Influence dari E4 ke E5
R12. Association dari E8 ke E10
R13. Realization dari E13 ke E6
R14. Realization dari E12 ke E6
