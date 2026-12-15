Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 30 elements and 14 relationships.
Title: Zero Trust UC9 Layer 7 Attacks and Lateral Movement Protection

Elements:
E1. Label "UC9 -Layer 7 Attacks and Lateral Movement Protection Prevent attacks and unauthorized lateral movement within the enterprise should a host asset or user be compromised. This use case applies to both internal and external threats."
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
E16. Grouping "UC9 -Layer 7 Attacks and Lateral Movement Protection - Control Measures"
E17. Grouping "UC9 -Layer 7 Attacks and Lateral Movement Protection - Implemented Contorl Measures"
E18. Requirement "<<Control Measure>> Isolate workloads through implementation of micro segmentation and granularperimeters policy enforcement" (inside E16)
E19. BusinessService "<<Implemented Control Measure>> Microsegmentation" (inside E17)
E20. BusinessService "<<Implemented Control Measure>> Conditional access" (inside E17)
E21. Requirement "<<Control Measure>> Control access to content by allowing/blocking web requests through robust accesspolicies" (inside E16)
E22. BusinessService "<<Implemented Control Measure>> Security Information and Event Management (SIEM)" (inside E17)
E23. ApplicationService "<<Implemented Control Measure>> Network Monitoring" (inside E17)
E24. Requirement "<<Control Measure>> Enable logging and alerting to monitor policy violation" (inside E16)
E25. BusinessService "<<Implemented Control Measure>> Data Loss Prevention (DLP)" (inside E17)
E26. ApplicationService "<<Implemented Control Measure>> Threat Intelligence" (inside E17)
E27. Requirement "<<Control Measure>> Implement monitoring of user behavior and activities and detect anomalies" (inside E16)
E28. BusinessService "<<Implemented Control Measure>> User Entity Behavior Analytics (UEBA)" (inside E17)
E29. TechnologyService "<<Implemented Control Measure>> Web application Firewall" (inside E17)
E30. Requirement "<<Control Measure>> Intelligent network traffic monitoring, breach detection and proactive response" (inside E16)

Relationships:
R1. Realization from E17 to E16
R2. Influence from E17 to E8
R3. Specialization from E16 to E12
R4. Realization from E16 to E13
R5. Association from E10 to E17
R6. Association from E6 to E5
R7. Triggering from E2 to E3
R8. Association from E3 to E8
R9. Triggering from E3 to E4
R10. Association from E4 to E8
R11. Influence from E4 to E5
R12. Association from E8 to E10
R13. Realization from E13 to E6
R14. Realization from E12 to E6
