Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 30 elemen dan 14 hubungan.
Judul: Zero Trust UC9 Layer 7 Attacks and Lateral Movement Protection

Elemen:
E1. Label "UC9 -Layer 7 Attacks and Lateral Movement Protection Prevent attacks and unauthorized lateral movement within the enterprise should a host asset or user be compromised. This use case applies to both internal and external threats."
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
E16. Grouping "UC9 -Layer 7 Attacks and Lateral Movement Protection - Control Measures"
E17. Grouping "UC9 -Layer 7 Attacks and Lateral Movement Protection - Implemented Contorl Measures"
E18. Requirement "<<Control Measure>> Isolate workloads through implementation of micro segmentation and granularperimeters policy enforcement" (di dalam E16)
E19. BusinessService "<<Implemented Control Measure>> Microsegmentation" (di dalam E17)
E20. BusinessService "<<Implemented Control Measure>> Conditional access" (di dalam E17)
E21. Requirement "<<Control Measure>> Control access to content by allowing/blocking web requests through robust accesspolicies" (di dalam E16)
E22. BusinessService "<<Implemented Control Measure>> Security Information and Event Management (SIEM)" (di dalam E17)
E23. ApplicationService "<<Implemented Control Measure>> Network Monitoring" (di dalam E17)
E24. Requirement "<<Control Measure>> Enable logging and alerting to monitor policy violation" (di dalam E16)
E25. BusinessService "<<Implemented Control Measure>> Data Loss Prevention (DLP)" (di dalam E17)
E26. ApplicationService "<<Implemented Control Measure>> Threat Intelligence" (di dalam E17)
E27. Requirement "<<Control Measure>> Implement monitoring of user behavior and activities and detect anomalies" (di dalam E16)
E28. BusinessService "<<Implemented Control Measure>> User Entity Behavior Analytics (UEBA)" (di dalam E17)
E29. TechnologyService "<<Implemented Control Measure>> Web application Firewall" (di dalam E17)
E30. Requirement "<<Control Measure>> Intelligent network traffic monitoring, breach detection and proactive response" (di dalam E16)

Hubungan:
R1. Realization dari E17 ke E16
R2. Influence dari E17 ke E8
R3. Specialization dari E16 ke E12
R4. Realization dari E16 ke E13
R5. Association dari E10 ke E17
R6. Association dari E6 ke E5
R7. Triggering dari E2 ke E3
R8. Association dari E3 ke E8
R9. Triggering dari E3 ke E4
R10. Association dari E4 ke E8
R11. Influence dari E4 ke E5
R12. Association dari E8 ke E10
R13. Realization dari E13 ke E6
R14. Realization dari E12 ke E6
