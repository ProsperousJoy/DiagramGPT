Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 29 elemen dan 14 hubungan.
Judul: Zero Trust UC3 Authorized user access through unmanaged devices

Elemen:
E1. Label "UC 3 Authorized user access through unmanaged devices The authorized user requires secure access to a corporate application/resource via an unmanaged device."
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
E16. Grouping "UC3 Authorized user access through unmanaged devices - Implemented Control Measures"
E17. Grouping "UC3 Authorized user access through unmanaged devices - Control Measures"
E18. Requirement "<<Control Measure>> Limited access to the organization’s resources from unmanaged devices throughconditional access controls" (di dalam E17)
E19. BusinessService "<<Implemented Control Measure>> Multi-factor authentication (MFA)" (di dalam E16)
E20. Requirement "<<Control Measure>> Enforced device authentication prior to access corporate resources" (di dalam E17)
E21. BusinessService "<<Implemented Control Measure>> Data Loss Prevention (DLP)" (di dalam E16)
E22. Requirement "<<Control Measure>> Leverage multi factor authentication (MFA) as part of the authentication process for the user" (di dalam E17)
E23. BusinessService "<<Implemented Control Measure>> User Entity Behavior Analytics (UEBA)" (di dalam E16)
E24. Requirement "<<Control Measure>> Continuous visibility and control" (di dalam E17)
E25. ApplicationService "<<Implemented Control Measure>> In-app and session monitoring" (di dalam E16)
E26. Requirement "<<Control Measure>> End to end encryption of traffic" (di dalam E17)
E27. ApplicationService "<<Implemented Control Measure>> End-to-end encryption" (di dalam E16)
E28. Requirement "<<Control Measure>> Device security assessment to ensure required security posture is in place prior togranting access" (di dalam E17)
E29. ApplicationService "<<Implemented Control Measure>> Device Management" (di dalam E16)

Hubungan:
R1. Association dari E16 ke E10
R2. Realization dari E16 ke E17
R3. Influence dari E16 ke E8
R4. Specialization dari E17 ke E12
R5. Realization dari E17 ke E13
R6. Association dari E6 ke E5
R7. Triggering dari E2 ke E3
R8. Association dari E3 ke E8
R9. Triggering dari E3 ke E4
R10. Association dari E4 ke E8
R11. Influence dari E4 ke E5
R12. Association dari E8 ke E10
R13. Realization dari E13 ke E6
R14. Realization dari E12 ke E6
